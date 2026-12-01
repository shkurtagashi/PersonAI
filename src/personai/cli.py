"""Command-line entry point. Phase 1: `personai check` validates the config."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from personai.config import DEFAULT_CONFIG_PATH, ConfigError, load_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="personai")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="Validate config/feeds.yaml")
    check.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)

    args = parser.parse_args(argv)

    if args.command == "check":
        try:
            cfg = load_config(args.config)
        except (ConfigError, OSError) as exc:
            print(f"Config error: {exc}", file=sys.stderr)
            return 1
        feeds = sum(len(t.feeds) for t in cfg.topics)
        print(f"OK: {len(cfg.topics)} topics, {feeds} feeds")
        return 0

    return 2  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
