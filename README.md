# PersonAI

A personal news portal: GitHub Actions fetches headlines once a day across **Tech & AI**, **World**, **Business & Finance**, and **Science**, then publishes a static site to GitHub Pages. An optional AI daily brief (Claude API) switches on once an `ANTHROPIC_API_KEY` secret is added.

## Status

| Phase | Scope | State |
|---|---|---|
| 1 | Skeleton, CI, security scanning, branch protection | ✅ |
| 2 | Feed fetcher + data model | ⏳ |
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
```

## Adding a news source

Edit [`config/feeds.yaml`](config/feeds.yaml), then open a PR. CI validates the file. Feeds must use `https://`.

## CI/CD

- **CI** (`.github/workflows/ci.yml`): ruff lint + format, mypy (strict), pytest with ≥80% coverage, config validation, and dependency review on PRs.
- **CodeQL**: weekly and on every PR, for Python and the workflow files.
- **Dependabot**: weekly grouped updates for Python packages and Actions.
- All third-party actions are pinned to commit SHAs. Workflows default to read-only permissions.
- `main` is protected: a PR with green CI is required, and history stays linear.
