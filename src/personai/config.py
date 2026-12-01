"""Load and validate the feed configuration (config/feeds.yaml)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

DEFAULT_CONFIG_PATH = Path("config/feeds.yaml")


class ConfigError(ValueError):
    """Raised when the feed configuration is malformed."""


@dataclass(frozen=True)
class Feed:
    name: str
    url: str


@dataclass(frozen=True)
class Topic:
    slug: str
    title: str
    feeds: tuple[Feed, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class Config:
    topics: tuple[Topic, ...]
    max_items_per_topic: int = 30


def _require(mapping: dict[str, Any], key: str, where: str) -> Any:
    if key not in mapping:
        raise ConfigError(f"Missing '{key}' in {where}")
    return mapping[key]


def parse_config(raw: Any) -> Config:
    """Turn parsed YAML into a validated Config."""
    if not isinstance(raw, dict):
        raise ConfigError("Config root must be a mapping")

    raw_topics = _require(raw, "topics", "config root")
    if not isinstance(raw_topics, list) or not raw_topics:
        raise ConfigError("'topics' must be a non-empty list")

    topics: list[Topic] = []
    seen: set[str] = set()
    for i, t in enumerate(raw_topics):
        where = f"topics[{i}]"
        if not isinstance(t, dict):
            raise ConfigError(f"{where} must be a mapping")
        slug = str(_require(t, "slug", where))
        if slug in seen:
            raise ConfigError(f"Duplicate topic slug '{slug}'")
        seen.add(slug)

        raw_feeds = _require(t, "feeds", where)
        if not isinstance(raw_feeds, list) or not raw_feeds:
            raise ConfigError(f"{where}.feeds must be a non-empty list")
        feeds: list[Feed] = []
        for j, f in enumerate(raw_feeds):
            fwhere = f"{where}.feeds[{j}]"
            if not isinstance(f, dict):
                raise ConfigError(f"{fwhere} must be a mapping")
            url = str(_require(f, "url", fwhere))
            if not url.startswith("https://"):
                raise ConfigError(f"{fwhere}.url must use https://")
            feeds.append(Feed(name=str(_require(f, "name", fwhere)), url=url))

        topics.append(Topic(slug=slug, title=str(_require(t, "title", where)), feeds=tuple(feeds)))

    max_items = raw.get("max_items_per_topic", 30)
    if not isinstance(max_items, int) or max_items <= 0:
        raise ConfigError("'max_items_per_topic' must be a positive integer")

    return Config(topics=tuple(topics), max_items_per_topic=max_items)


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> Config:
    """Read and validate the YAML config file at `path`."""
    with path.open(encoding="utf-8") as fh:
        return parse_config(yaml.safe_load(fh))
