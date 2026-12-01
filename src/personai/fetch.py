"""Fetch every configured feed and assemble the news bundle.

Design goals:
- One slow or broken feed never fails the whole run (errors are recorded, not raised).
- A topic whose feeds all fail keeps the previous run's articles (marked stale),
  so the portal never goes blank.
- Feeds are fetched concurrently with timeouts, retries, and a size cap.
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx

from personai import __version__
from personai.config import Config, Feed
from personai.models import Article, FeedError, NewsBundle, TopicNews, articles_from_json
from personai.parse import merge_articles, parse_feed

USER_AGENT = f"PersonAI-news-bot/{__version__} (personal RSS reader)"
TIMEOUT = httpx.Timeout(15.0, connect=5.0)
MAX_FEED_BYTES = 5 * 1024 * 1024
RETRIES = 2
MAX_WORKERS = 8


class FeedFetchError(Exception):
    """A feed could not be fetched; worth retrying (network error, 5xx, 429)."""


class PermanentFeedError(FeedFetchError):
    """A feed failed in a way retrying won't fix (4xx, oversized)."""


def make_client(transport: httpx.BaseTransport | None = None) -> httpx.Client:
    return httpx.Client(
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/rss+xml, application/atom+xml, application/xml;q=0.9, */*;q=0.5",
        },
        timeout=TIMEOUT,
        follow_redirects=True,
        transport=transport,
    )


def fetch_bytes(
    client: httpx.Client, url: str, sleep: Callable[[float], None] = time.sleep
) -> bytes:
    """GET a feed, retrying network errors and 5xx/429 with backoff; 4xx fails at once."""
    last = FeedFetchError("no attempts made")
    for attempt in range(RETRIES + 1):
        try:
            with client.stream("GET", url) as resp:
                status = resp.status_code
                if status == 429 or status >= 500:
                    raise FeedFetchError(f"HTTP {status}")
                if status >= 400:
                    raise PermanentFeedError(f"HTTP {status}")
                body = bytearray()
                for chunk in resp.iter_bytes():
                    body.extend(chunk)
                    if len(body) > MAX_FEED_BYTES:
                        raise PermanentFeedError("feed exceeds size limit")
                return bytes(body)
        except PermanentFeedError:
            raise
        except FeedFetchError as exc:
            last = exc
        except httpx.HTTPError as exc:
            last = FeedFetchError(f"{type(exc).__name__}: {exc}")
        if attempt < RETRIES:
            sleep(2**attempt)
    raise last


def load_previous(path: Path) -> dict[str, list[Article]]:
    """Read the last good output so failed topics can fall back to it."""
    try:
        raw: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        return {t["slug"]: articles_from_json(t["articles"]) for t in raw.get("topics", [])}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def build_bundle(
    config: Config,
    client: httpx.Client,
    previous: dict[str, list[Article]] | None = None,
    now: datetime | None = None,
    sleep: Callable[[float], None] = time.sleep,
) -> NewsBundle:
    now = now or datetime.now(UTC)
    previous = previous or {}
    jobs = [(topic.slug, feed) for topic in config.topics for feed in topic.feeds]

    def run(job: tuple[str, Feed]) -> tuple[str, list[Article] | FeedError]:
        slug, feed = job
        try:
            return slug, parse_feed(fetch_bytes(client, feed.url, sleep), feed.name, now)
        except Exception as exc:  # one bad feed must never sink the run
            return slug, FeedError(feed=feed.name, url=feed.url, error=str(exc)[:200])

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        results = list(pool.map(run, jobs))

    errors: list[FeedError] = []
    per_topic: dict[str, list[list[Article]]] = {t.slug: [] for t in config.topics}
    for slug, outcome in results:
        if isinstance(outcome, FeedError):
            errors.append(outcome)
        else:
            per_topic[slug].append(outcome)

    topics: list[TopicNews] = []
    for topic in config.topics:
        merged = merge_articles(per_topic[topic.slug], config.max_items_per_topic)
        if merged:
            topics.append(TopicNews(topic.slug, topic.title, merged))
        else:
            topics.append(
                TopicNews(topic.slug, topic.title, previous.get(topic.slug, []), stale=True)
            )
    return NewsBundle(generated_at=now, topics=topics, errors=errors)


def write_bundle(bundle: NewsBundle, path: Path) -> None:
    """Write atomically so a crash never leaves a half-written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(bundle.to_json(), ensure_ascii=False, indent=2) + "\n", "utf-8")
    tmp.replace(path)
