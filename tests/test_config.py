from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from personai.cli import main
from personai.config import ConfigError, load_config, parse_config

REPO_CONFIG = Path(__file__).resolve().parents[1] / "config" / "feeds.yaml"


def _valid() -> dict[str, Any]:
    return {
        "topics": [
            {
                "slug": "tech",
                "title": "Tech",
                "feeds": [{"name": "HN", "url": "https://x.test/rss"}],
            }
        ]
    }


def test_repo_config_is_valid() -> None:
    cfg = load_config(REPO_CONFIG)
    assert {t.slug for t in cfg.topics} == {"tech-ai", "world", "business", "science"}
    assert all(t.feeds for t in cfg.topics)


def test_parse_valid_defaults() -> None:
    cfg = parse_config(_valid())
    assert cfg.max_items_per_topic == 30
    assert cfg.topics[0].feeds[0].name == "HN"


@pytest.mark.parametrize(
    ("mutate", "message"),
    [
        (lambda c: c.pop("topics"), "Missing 'topics'"),
        (lambda c: c.update(topics=[]), "non-empty list"),
        (lambda c: c["topics"].append(c["topics"][0]), "Duplicate topic slug"),
        (lambda c: c["topics"][0]["feeds"][0].update(url="http://x.test"), "https://"),
        (lambda c: c["topics"][0].update(feeds=[]), "feeds must be a non-empty list"),
        (lambda c: c["topics"][0]["feeds"][0].pop("name"), "Missing 'name'"),
        (lambda c: c.update(max_items_per_topic=0), "positive integer"),
        (lambda c: c.update(topics=["oops"]), "must be a mapping"),
        (lambda c: c["topics"][0].update(feeds=["oops"]), "must be a mapping"),
    ],
)
def test_parse_rejects_bad_config(mutate: Any, message: str) -> None:
    raw = _valid()
    mutate(raw)
    with pytest.raises(ConfigError, match=message):
        parse_config(raw)


def test_parse_rejects_non_mapping_root() -> None:
    with pytest.raises(ConfigError, match="root must be a mapping"):
        parse_config(["not", "a", "dict"])


def test_cli_check_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["check", "--config", str(REPO_CONFIG)]) == 0
    assert "OK: 4 topics" in capsys.readouterr().out


def test_cli_check_missing_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["check", "--config", str(tmp_path / "nope.yaml")]) == 1
    assert "Config error" in capsys.readouterr().err
