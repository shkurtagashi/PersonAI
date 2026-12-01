# PersonAI

A personal news portal: GitHub Actions fetches headlines once a day across **Tech & AI**, **World**, **Business & Finance**, and **Science**, then publishes a static site to GitHub Pages. An optional AI daily brief (Claude API) switches on once an `ANTHROPIC_API_KEY` secret is added.

## Status

| Phase | Scope | State |
|---|---|---|
| 1 | Skeleton, CI, security scanning, branch protection | ✅ |
| 2 | Feed fetcher + data model | ✅ |
| 3 | Portal UI: build on the Context Atlas prototype (`index.html`, `app.js`, `styles.css`) | ⏳ |
| 4 | Pages deploy + daily cron | ⏳ |
| 5 | AI daily brief (off until key added) | ⏳ |

## Local development

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                          # install deps into .venv
uv run pre-commit install        # enable git hooks
uv run pytest                    # tests + coverage
uv run personai check            # validate config/feeds.yaml
uv run personai fetch            # fetch all feeds into data/news.json
```

## How fetching works

- All feeds are fetched in parallel with timeouts, a 5 MB size cap, and retries (with backoff) on network errors, 5xx, and 429.
- Articles are cleaned (HTML stripped, descriptions trimmed), de-duplicated by canonical URL (tracking params removed) and by title, then sorted newest first.
- Each source gets a fair share of a topic's slots, so one busy feed can't crowd out the rest.
- A broken feed never fails the run. If every feed in a topic fails, the topic keeps the previous run's articles and is marked `stale`. The command exits non-zero only if more than half the feeds fail.

## Adding a news source

Edit [`config/feeds.yaml`](config/feeds.yaml), then open a PR. CI validates the file. Feeds must use `https://`.

## CI/CD

- **CI** (`.github/workflows/ci.yml`): ruff lint + format, mypy (strict), pytest with ≥80% coverage, config validation, and dependency review on PRs.
- **CodeQL**: weekly and on every PR, for Python and the workflow files.
- **Dependabot**: weekly grouped updates for Python packages and Actions.
- All third-party actions are pinned to commit SHAs. Workflows default to read-only permissions.
- `main` is protected: a PR with green CI is required, and history stays linear.
