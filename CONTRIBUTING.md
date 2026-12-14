# Contributing to DeskBison

Start with the [project charter](docs/project-charter.md), [architecture](docs/architecture.md) and [agent instructions](AGENTS.md). The [roadmap](docs/roadmap.md) lists open work by subsystem. Pick one observable change and identify the CLI, Python or Studio caller that a user would exercise.

## Set up a checkout

Use Python 3.10–3.12, Node 24 and Git. [The quickstart](README.md#quickstart) covers virtual environment creation and activation. From the repository root, install the Python test dependencies and both locked Node dependency trees.

```sh
python -m pip install -e ".[dev,serve,tui,tokenizers,data,pretrained,export]"
npm ci
npm ci --prefix web
```

The root package provides Agent Scopeway. The `web/` package builds Studio. The Python suite runs frontend workflow tests, so install the web dependencies even for a Python-only change. The [native guide](native/deskbison-tokenizers/README.md) covers Rust, Maturin and the one-time Cargo fetch.

Use fresh output directories for experiments. The [public CPU example](README.md#train-and-evaluate-a-tiny-model) creates its own fixtures. Keep personal files, model weights, datasets, credentials, traces, cache directories and local reports outside the change.

## Agent Scopeway

The root [lockfile](package-lock.json) pins [Agent Scopeway](https://github.com/najuaircrack/agent-scopeway) to a Git commit. Use the local executable from the repository root. In Windows PowerShell, `npm.cmd` and `npx.cmd` also work when script execution is restricted.

```sh
npx --offline scopeway blueprint match --file src/deskbison/agent/actions.py
npx --offline scopeway blueprint match --file web/src/pages/Operator.tsx
npx --offline scopeway check --only scopeway --strict
npm run check
npx --offline scopeway ux check
npx --offline scopeway explain
```

Change the match path to the file you plan to edit. Read the examples, the caller and its tests. If no blueprint matches, follow neighboring files. For Studio, also review [the UX contract](.scopeway/ux.json) and inspect any warnings in the interface at wide and narrow widths.

The focused check exercises the [Scopeway integration tests](tests/scopeway.test.mjs). `npm run check` runs `scopeway check` with the [repository configuration](.scopeway/config.json). It covers those tests, the Python check, Vitest, web lint, a separate build in `.work/scopeway/web-dist` and the UX scan. The Python launcher looks for the active virtual environment, otherwise the checkout's `.venv`, then falls back to `python` on PATH.

Strict mode treats hygiene warnings as failures, including the 600-line limit. The [verification ledger](GATES.md) lists the current exceptions and the result of the standard run.

Scopeway executes with your local permissions. Keep sensitive inputs out of examples and logs. The repository already includes its instructions and blueprints. Rerunning `scopeway init` can replace the managed block in `AGENTS.md`.

## Verification

Run these from the repository root after dependency setup. The first two commands are equivalent.

```sh
make test
python scripts/check.py
```

The [documentation tests](tests/test_documentation.py) validate local links and headings, CLI examples, the manual action array and the shared logo. Run them directly with `python -m pytest -q tests/test_documentation.py`. When a guide changes, run its examples against a fresh public fixture as well.

The [offline check](scripts/check.py) runs Ruff, checks both generated references and executes pytest with model downloads disabled. It stops at the first failure. For a detailed skip summary run `python -m pytest -q -ra -o addopts=`.

| Change | Additional command | What to inspect |
| --- | --- | --- |
| CLI or configuration | `python scripts/generate_cli_docs.py` and `python scripts/generate_config_docs.py` | Review the generated Markdown and run both generators again with `--check`. |
| [Studio](web/README.md) | `python scripts/check.py --web` | Vitest, production build, lint, packaged assets, keyboard and narrow-screen behavior. |
| [Rust extension](native/deskbison-tokenizers/README.md) | `python scripts/check.py --native` | Locked offline Cargo tests and Python fallback parity. |
| Distribution | `python scripts/check.py --package` | Inspect both archives for the CLI, Studio, public fixtures and any private paths. |
| Combined release checks | `python scripts/check.py --all` | Runs the Python, Studio, Rust and package checks. Container and remote CI jobs are separate. |

A Studio release requires the production build under `src/deskbison/web_dist/`. Run it before building the wheel. Scopeway's separate output directory leaves the packaged UI untouched. See [the verification ledger](GATES.md) for recorded results and open checks.

## Prepare a change for review

1. Check `git status --short` and reproduce the current behavior. Add a focused regression for the public path and at least one failure case.
2. Preserve saved formats or provide a tested migration. Keep tool approvals explicit. For model changes, record the data split, seed, held-out results, failed tasks, latency and memory where relevant.
3. Update the affected guide, [changelog](CHANGELOG.md) and [roadmap](docs/roadmap.md) with the actual outcome. Follow the [logo guide](docs/brand.md) for brand assets.
4. Inspect `git diff --check`, `git status --short`, the full diff and any new files. Report failed or skipped checks and the environment required to complete them.
