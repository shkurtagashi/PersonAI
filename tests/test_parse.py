from __future__ import annotations

from datetime import UTC, datetime, timedelta

from personai.models import Article
from personai.parse import article_id, canonical_url, clean_text, merge_articles, parse_feed
from sample_feeds import ATOM, RSS


def test_clean_text_strips_html_and_entities() -> None:
    assert clean_text("<p>Fish &amp;  <b>chips</b></p>\n") == "Fish & chips"


def test_clean_text_truncates_on_word_boundary() -> None:
    assert clean_text("one two three four", limit=10) == "one two…"


def test_canonical_url_drops_tracking_and_normalizes() -> None:
    assert canonical_url("http://WWW.Example.test/a/?utm_source=x&id=1&fbclid=z#frag") == (
        "https://example.test/a?id=1"
    )


def test_canonical_url_keeps_non_tracking_params_that_look_similar() -> None:
    assert canonical_url("https://x.test/p?refresh=1&reference=2") == (
        "https://x.test/p?refresh=1&reference=2"
    )


def test_article_id_is_stable_across_url_variants() -> None:
    assert article_id("https://example.test/a?id=1") == article_id(
        "http://www.example.test/a/?id=1&utm_medium=rss"
    )


def test_parse_rss(now: datetime) -> None:
    arts = parse_feed(RSS, "Example", now)
    assert [a.title for a in arts] == ["Newest & best story", "Older story", "Future-dated story"]
    first = arts[0]
    assert first.source == "Example"
    assert first.description == "Hello world ."
    assert first.published == datetime(2026, 12, 1, 10, tzinfo=UTC)
    assert arts[2].published == now  # future dates are clamped


def test_parse_atom(now: datetime) -> None:
    arts = parse_feed(ATOM, "Atom", now)
    assert {a.title for a in arts} == {"Newest & best story", "Atom only"}


def test_parse_missing_date_falls_back_to_now(now: datetime) -> None:
    rss = (
        b"<rss><channel><item><title>T</title><link>https://x.test/t</link></item></channel></rss>"
    )
    assert parse_feed(rss, "S", now)[0].published == now


def test_parse_garbage_returns_empty(now: datetime) -> None:
    assert parse_feed(b"not xml at all", "S", now) == []


def _art(title: str, url: str, hours_ago: int, now: datetime) -> Article:
    return Article(article_id(url), title, url, "S", now - timedelta(hours=hours_ago))


def test_merge_dedupes_by_url_and_title_and_sorts(now: datetime) -> None:
    a = _art("Story A", "https://x.test/a", 1, now)
    a_dup_url = _art("Story A (updated)", "https://www.x.test/a/", 3, now)
    a_dup_title = _art("story a!", "https://other.test/a", 2, now)
    b = _art("Story B", "https://x.test/b", 0, now)
    merged = merge_articles([[a, a_dup_url], [a_dup_title, b]], limit=10)
    assert [m.title for m in merged] == ["Story B", "Story A"]


def test_merge_respects_limit(now: datetime) -> None:
    arts = [_art(f"S{i}", f"https://x.test/{i}", i, now) for i in range(5)]
    assert len(merge_articles([arts], limit=3)) == 3


def test_merge_gives_each_source_a_fair_share(now: datetime) -> None:
    def from_source(source: str, n: int, start: int) -> list[Article]:
        return [
            Article(
                article_id(f"https://{source}.test/{i}"),
                f"{source} {i}",
                f"https://{source}.test/{i}",
                source,
                now - timedelta(hours=start + i),
            )
            for i in range(n)
        ]

    busy = from_source("busy", 20, start=0)  # 20 fresh stories
    slow = from_source("slow", 3, start=100)  # 3 much older stories
    merged = merge_articles([busy, slow], limit=10)
    assert len(merged) == 10
    assert sum(a.source == "slow" for a in merged) == 3  # not crowded out
    assert merged == sorted(merged, key=lambda a: a.published, reverse=True)


def test_merge_fills_spare_slots_from_busy_source(now: datetime) -> None:
    busy = [_art(f"B{i}", f"https://b.test/{i}", i, now) for i in range(10)]
    lone = Article(article_id("https://l.test/1"), "L", "https://l.test/1", "lonely", now)
    merged = merge_articles([busy, [lone]], limit=8)
    assert len(merged) == 8  # fair share is 4 each; lonely has only 1, busy fills the rest
