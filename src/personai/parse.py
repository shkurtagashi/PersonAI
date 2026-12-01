"""Turn raw RSS/Atom bytes into clean, de-duplicated Article objects."""

from __future__ import annotations

import hashlib
import html
import re
from calendar import timegm
from collections.abc import Iterable
from datetime import UTC, datetime
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import feedparser

from personai.models import Article

DESCRIPTION_MAX_CHARS = 280
_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_TRACKING_PREFIXES = ("utm_",)
_TRACKING_PARAMS = frozenset({"fbclid", "gclid", "mc_cid", "mc_eid", "ref", "cmpid"})


def clean_text(value: str, limit: int | None = None) -> str:
    """Strip HTML tags/entities and collapse whitespace; optionally truncate on a word."""
    text = _WS_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", value))).strip()
    if limit is not None and len(text) > limit:
        cut = text[:limit].rsplit(" ", 1)[0].rstrip(",.;:-")
        text = f"{cut}…"
    return text


def canonical_url(url: str) -> str:
    """Normalize a URL so the same story from different links de-duplicates."""
    parts = urlsplit(url.strip())
    query = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if not (k.lower().startswith(_TRACKING_PREFIXES) or k.lower() in _TRACKING_PARAMS)
    ]
    return urlunsplit(
        (
            "https" if parts.scheme in ("http", "https") else parts.scheme,
            parts.netloc.lower().removeprefix("www."),
            parts.path.rstrip("/") or "/",
            urlencode(query),
            "",
        )
    )


def article_id(url: str) -> str:
    return hashlib.sha256(canonical_url(url).encode()).hexdigest()[:16]


def _published(entry: Any, fallback: datetime) -> datetime:
    for key in ("published_parsed", "updated_parsed", "created_parsed"):
        struct = entry.get(key)
        if struct:
            return datetime.fromtimestamp(timegm(struct), tz=UTC)
    return fallback


def parse_feed(content: bytes, source: str, now: datetime) -> list[Article]:
    """Parse one feed's bytes. Entries without a title or http(s) link are skipped."""
    parsed = feedparser.parse(content)
    articles: list[Article] = []
    for entry in parsed.entries:
        title = clean_text(entry.get("title", ""))
        link = str(entry.get("link", "")).strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        published = _published(entry, now)
        if published > now:  # some feeds post-date entries; don't let them pin to the top
            published = now
        articles.append(
            Article(
                id=article_id(link),
                title=title,
                url=link,
                source=source,
                published=published,
                description=clean_text(
                    entry.get("summary", "") or entry.get("description", ""),
                    DESCRIPTION_MAX_CHARS,
                ),
            )
        )
    return articles


def _title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def merge_articles(batches: Iterable[list[Article]], limit: int) -> list[Article]:
    """Combine feeds for one topic: de-duplicated by URL and title, newest first.

    Each source first gets a fair share of the slots (so one prolific feed can't
    crowd out the others); any slots left over are filled with the newest remaining
    articles regardless of source.
    """
    seen_ids: set[str] = set()
    seen_titles: set[str] = set()
    unique: list[Article] = []
    for art in sorted(
        (a for batch in batches for a in batch), key=lambda a: a.published, reverse=True
    ):
        tkey = _title_key(art.title)
        if art.id in seen_ids or tkey in seen_titles:
            continue
        seen_ids.add(art.id)
        seen_titles.add(tkey)
        unique.append(art)

    sources = {a.source for a in unique}
    fair_share = -(-limit // max(len(sources), 1))  # ceil division
    per_source: dict[str, int] = {}
    picked: list[Article] = []
    leftovers: list[Article] = []
    for art in unique:
        if per_source.get(art.source, 0) < fair_share:
            per_source[art.source] = per_source.get(art.source, 0) + 1
            picked.append(art)
        else:
            leftovers.append(art)

    picked = sorted(picked, key=lambda a: a.published, reverse=True)[:limit]
    picked += leftovers[: limit - len(picked)]
    return sorted(picked, key=lambda a: a.published, reverse=True)
