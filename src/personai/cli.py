"""Command-line entry point.

personai check            validate config/feeds.yaml
personai fetch            fetch all feeds into data/news.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from personai.config import DEFAULT_CONFIG_PATH, ConfigError, load_config
from personai.fetch import build_bundle, load_previous, make_client, write_bundle

DEFAULT_OUTPUT_PATH = Path("data/news.json")


def _cmd_check(config_path: Path) -> int:
    try:
        cfg = load_config(config_path)
    except (ConfigError, OSError) as exc:
        print(f"Config error: {exc}", file=sys.stderr)
        return 1
    feeds = sum(len(t.feeds) for t in cfg.topics)
    print(f"OK: {len(cfg.topics)} topics, {feeds} feeds")
    return 0


def _cmd_fetch(config_path: Path, out: Path, max_failure_ratio: float) -> int:
    try:
        cfg = load_config(config_path)
    except (ConfigError, OSError) as exc:
        print(f"Config error: {exc}", file=sys.stderr)
        return 1

    with make_client() as client:
        bundle = build_bundle(cfg, client, previous=load_previous(out))
    write_bundle(bundle, out)

    total_feeds = sum(len(t.feeds) for t in cfg.topics)
    for t in bundle.topics:
        flag = " (stale: kept previous)" if t.stale else ""
        print(f"{t.title:<22} {len(t.articles):>3} articles{flag}")
    for e in bundle.errors:
        print(f"::warning title=Feed failed::{e.feed}: {e.error}")
    print(f"Wrote {out} ({total_feeds - len(bundle.errors)}/{total_feeds} feeds OK)")

    if total_feeds and len(bundle.errors) / total_feeds > max_failure_ratio:
        print(
            f"Too many feeds failed ({len(bundle.errors)}/{total_feeds}); failing the run.",
            file=sys.stderr,
        )
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="personai")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="Validate the feed config")
    fetch = sub.add_parser("fetch", help="Fetch all feeds into a JSON file")
    fetch.add_argument("--out", type=Path, default=DEFAULT_OUTPUT_PATH)
    fetch.add_argument(
        "--max-failure-ratio",
        type=float,
        default=0.5,
        help="Exit non-zero if more than this share of feeds fail (default 0.5)",
    )

    args = parser.parse_args(argv)
    if args.command == "check":
        return _cmd_check(args.config)
    if args.command == "fetch":
        return _cmd_fetch(args.config, args.out, args.max_failure_ratio)
    return 2  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
