"""Data model for fetched news and the JSON file the portal reads."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any

SCHEMA_VERSION = 1


@dataclass(frozen=True)
class Article:
    """One headline. Field names mirror the portal UI's event objects."""

    id: str
    title: str
    url: str
    source: str
    published: datetime
    description: str = ""


@dataclass(frozen=True)
class FeedError:
    feed: str
    url: str
    error: str


@dataclass
class TopicNews:
    slug: str
    title: str
    articles: list[Article] = field(default_factory=list)
    stale: bool = False  # True when we fell back to the previous run's articles


@dataclass
class NewsBundle:
    generated_at: datetime
    topics: list[TopicNews]
    errors: list[FeedError] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        return {
            "schema_version": SCHEMA_VERSION,
            "generated_at": self.generated_at.isoformat(),
            "topics": [
                {
                    "slug": t.slug,
                    "title": t.title,
                    "stale": t.stale,
                    "articles": [
                        {**asdict(a), "published": a.published.isoformat()} for a in t.articles
                    ],
                }
                for t in self.topics
            ],
            "errors": [asdict(e) for e in self.errors],
        }


def articles_from_json(raw: list[dict[str, Any]]) -> list[Article]:
    """Rebuild articles from a previous run's JSON (used for stale fallback)."""
    return [
        Article(
            id=str(a["id"]),
            title=str(a["title"]),
            url=str(a["url"]),
            source=str(a["source"]),
            published=datetime.fromisoformat(str(a["published"])),
            description=str(a.get("description", "")),
        )
        for a in raw
    ]
