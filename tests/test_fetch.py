from __future__ import annotations

import json
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

import httpx
import pytest

from personai import cli
from personai.config import Config, Feed, Topic
from personai.fetch import (
    MAX_FEED_BYTES,
    FeedFetchError,
    PermanentFeedError,
    build_bundle,
    fetch_bytes,
    load_previous,
    make_client,
    write_bundle,
)
from sample_feeds import ATOM, RSS

Handler = Callable[[httpx.Request], httpx.Response]


def _client(handler: Handler) -> httpx.Client:
    return make_client(transport=httpx.MockTransport(handler))


def _no_sleep(_: float) -> None:
    pass


def _routes(routes: dict[str, httpx.Response]) -> Handler:
    def handler(request: httpx.Request) -> httpx.Response:
        return routes.get(str(request.url), httpx.Response(404))

    return handler


CONFIG = Config(
    topics=(
        Topic(
            "tech",
            "Tech",
            (Feed("RSS", "https://feeds.test/rss"), Feed("Atom", "https://feeds.test/atom")),
        ),
        Topic("world", "World", (Feed("Down", "https://feeds.test/down"),)),
    ),
    max_items_per_topic=10,
)


# ---------- fetch_bytes ----------


def test_fetch_bytes_retries_then_succeeds() -> None:
    calls = {"n": 0}

    def handler(_: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        return httpx.Response(503) if calls["n"] < 3 else httpx.Response(200, content=b"ok")

    with _client(handler) as c:
        assert fetch_bytes(c, "https://f.test", sleep=_no_sleep) == b"ok"
    assert calls["n"] == 3


def test_fetch_bytes_gives_up_after_retries() -> None:
    with (
        _client(lambda _: httpx.Response(500)) as c,
        pytest.raises(FeedFetchError, match="HTTP 500"),
    ):
        fetch_bytes(c, "https://f.test", sleep=_no_sleep)


def test_fetch_bytes_retries_network_errors() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("boom", request=request)

    with _client(handler) as c, pytest.raises(FeedFetchError, match="ConnectError"):
        fetch_bytes(c, "https://f.test", sleep=_no_sleep)


def test_fetch_bytes_does_not_retry_4xx() -> None:
    calls = {"n": 0}

    def handler(_: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        return httpx.Response(404)

    with _client(handler) as c, pytest.raises(PermanentFeedError, match="HTTP 404"):
        fetch_bytes(c, "https://f.test", sleep=_no_sleep)
    assert calls["n"] == 1


def test_fetch_bytes_enforces_size_limit() -> None:
    big = httpx.Response(200, content=b"x" * (MAX_FEED_BYTES + 1))
    with _client(lambda _: big) as c, pytest.raises(PermanentFeedError, match="size limit"):
        fetch_bytes(c, "https://f.test", sleep=_no_sleep)


def test_client_sends_user_agent() -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["ua"] = request.headers["user-agent"]
        return httpx.Response(200, content=b"")

    with _client(handler) as c:
        fetch_bytes(c, "https://f.test", sleep=_no_sleep)
    assert seen["ua"].startswith("PersonAI-news-bot/")


# ---------- build_bundle ----------

OK_ROUTES = {
    "https://feeds.test/rss": httpx.Response(200, content=RSS),
    "https://feeds.test/atom": httpx.Response(200, content=ATOM),
}


def test_build_bundle_merges_and_records_errors(now: datetime) -> None:
    with _client(_routes(OK_ROUTES)) as c:
        bundle = build_bundle(CONFIG, c, now=now, sleep=_no_sleep)

    tech, world = bundle.topics
    # RSS "Newest & best" and its Atom twin collapse into one; newest first.
    assert [a.title for a in tech.articles] == [
        "Future-dated story",
        "Atom only",
        "Newest & best story",
        "Older story",
    ]
    assert not tech.stale
    assert world.stale and world.articles == []
    assert [e.feed for e in bundle.errors] == ["Down"]


def test_build_bundle_falls_back_to_previous_for_failed_topic(
    now: datetime, tmp_path: Path
) -> None:
    out = tmp_path / "news.json"
    routes = {**OK_ROUTES, "https://feeds.test/down": httpx.Response(200, content=RSS)}
    with _client(_routes(routes)) as c:
        write_bundle(build_bundle(CONFIG, c, now=now, sleep=_no_sleep), out)

    # Next run: the world feed is down; it should keep yesterday's articles.
    with _client(_routes(OK_ROUTES)) as c:
        bundle = build_bundle(CONFIG, c, previous=load_previous(out), now=now, sleep=_no_sleep)
    world = bundle.topics[1]
    assert world.stale
    assert world.articles[0].title == "Future-dated story"


def test_load_previous_tolerates_missing_or_corrupt(tmp_path: Path) -> None:
    assert load_previous(tmp_path / "missing.json") == {}
    bad = tmp_path / "bad.json"
    bad.write_text("{not json")
    assert load_previous(bad) == {}


def test_write_bundle_json_shape(now: datetime, tmp_path: Path) -> None:
    out = tmp_path / "nested" / "news.json"
    with _client(_routes(OK_ROUTES)) as c:
        write_bundle(build_bundle(CONFIG, c, now=now, sleep=_no_sleep), out)
    data = json.loads(out.read_text())
    assert data["schema_version"] == 1
    assert data["generated_at"] == now.isoformat()
    art = data["topics"][0]["articles"][0]
    assert set(art) == {"id", "title", "url", "source", "published", "description"}
    assert not (tmp_path / "nested" / "news.json.tmp").exists()


# ---------- CLI ----------


@pytest.fixture
def config_file(tmp_path: Path) -> Path:
    path = tmp_path / "feeds.yaml"
    path.write_text(
        "topics:\n"
        "  - slug: tech\n    title: Tech\n    feeds:\n"
        "      - {name: RSS, url: 'https://feeds.test/rss'}\n"
        "      - {name: Atom, url: 'https://feeds.test/atom'}\n"
        "  - slug: world\n    title: World\n    feeds:\n"
        "      - {name: Down, url: 'https://feeds.test/down'}\n"
    )
    return path


def _patch_client(monkeypatch: pytest.MonkeyPatch, handler: Handler) -> None:
    monkeypatch.setattr(cli, "make_client", lambda: _client(handler))
    monkeypatch.setattr("personai.fetch.time.sleep", _no_sleep)


def test_cli_fetch_writes_file(
    monkeypatch: pytest.MonkeyPatch,
    config_file: Path,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    _patch_client(monkeypatch, _routes(OK_ROUTES))
    out = tmp_path / "news.json"
    assert cli.main(["--config", str(config_file), "fetch", "--out", str(out)]) == 0
    stdout = capsys.readouterr().out
    assert "2/3 feeds OK" in stdout
    assert "::warning title=Feed failed::Down" in stdout
    assert "(stale: kept previous)" in stdout
    assert out.exists()


def test_cli_fetch_fails_when_too_many_feeds_fail(
    monkeypatch: pytest.MonkeyPatch,
    config_file: Path,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    _patch_client(monkeypatch, lambda _: httpx.Response(500))
    args = ["--config", str(config_file), "fetch", "--out", str(tmp_path / "n.json")]
    assert cli.main(args) == 1
    assert "Too many feeds failed" in capsys.readouterr().err


def test_cli_fetch_bad_config(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["--config", str(tmp_path / "nope.yaml"), "fetch"]) == 1
    assert "Config error" in capsys.readouterr().err
