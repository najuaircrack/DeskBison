# DeskBison verification ledger

## Local results on December 15, 2026

The checks ran on Windows 11 with Python 3.12.10, PyTorch 2.13.0 CPU, Node 24.15.0, Rust 1.99.0 and Maturin 1.16.0. See [dependency setup](CONTRIBUTING.md#set-up-a-checkout) and [how to repeat the checks](CONTRIBUTING.md#verification). The initial pytest run could not use the shared temporary directory. A fresh writable directory for both `TEMP` and `TMP` resolved the 15 fixture setup errors.

| Command | Observed result |
| --- | --- |
| `make test` | Ruff, generated CLI and configuration references, and the Python suite passed. |
| `python -m pytest -q -ra -o addopts= --tb=short` | 417 passed, 1 skipped, 9 warnings in 140.67 seconds. Windows denied symlink creation in [the repository listing test](tests/test_repository_tools.py). Warnings covered dependency changes, ONNX tracing and legacy checkpoint counters. |
| `python scripts/check.py --all` | Passed the Python checks, 24 Studio tests, production build, lint, 12 locked offline Rust tests, and source and wheel builds. The rebuilt Studio matched the tracked assets. |
| `maturin build --locked --release --offline --manifest-path native/deskbison-tokenizers/Cargo.toml` | Built a CPython 3.12 wheel. An isolated install loaded the new module, required the native byte tokenizer and passed all 51 tests in [native tokenization](tests/test_native_tokenizer.py) and [data modernization](tests/test_data_modernization.py). |
| `npx --offline scopeway check` | All six configured commands passed. The focused strict check passed for the repository and packaging changes. |

The [earlier CI run at a064070](https://github.com/najuaircrack/DeskBison/actions/runs/49410034794) passed eight of nine jobs, including the container build. [Linux Rust tests](https://github.com/najuaircrack/DeskBison/actions/runs/49410034794/job/152082493041) failed to link Python symbols. The [native build](native/deskbison-tokenizers/README.md#verify-the-build) now enables PyO3 extension mode only through Maturin. Check the [workflow history](https://github.com/najuaircrack/DeskBison/actions/workflows/ci.yml) for the result on a specific revision.

### Scopeway across the full rename

- `npx --offline scopeway check --only scopeway --strict --base cc5c5f67` passed its integration command but exited 1. Nine files exceed the 600-line limit. They are the native tokenizer's `src/lib.rs` and the Python files `cli.py`, `data/formats.py`, `data/tokenizer.py`, `generation/engine.py`, `imports.py`, `training/trainer.py`, `tui.py` and `webapp.py` under `src/deskbison/`.
- `npx --offline scopeway ux check --base cc5c5f67` reported zero violations and six state advisories across 15 files. During the rename, Chromium checks opened all eleven Studio routes and exercised agent controls and replay at widths of 320, 390, 768 and 1366 pixels. Loading, empty and responsive states still need review when those views change.

## Public example results

These measurements come from the December rename exercises using the [public fixtures](scripts/make_public_fixtures.py). Each 300-step run used training seed 42, a 260-ID byte tokenizer, 128-token sequences, ten training groups and two validation groups. Evaluation sampled five batches with seed 1337. The small validation sets can repeat tokens across batches.

| CPU guide | Train / validation tokens | Supervised / masked labels | Held-out loss | Perplexity | Token accuracy |
| --- | ---: | ---: | ---: | ---: | ---: |
| [C infilling](docs/c-tiny.md) | 3,072 / 768 | 3,096 / 744 | 1.9050 | 6.7196 | 65.34% |
| [Assistant-only chat](docs/nano_chat_quickstart.md) | 1,280 / 256 | 598 / 938 | 3.0829 | 21.8218 | 18.49% |

Both the step-150 and final C checkpoints scored **0/4** on the [general smoke suite](configs/evals/smoke.jsonl). The chat reply was incoherent. The [three-step quickstart](README.md#train-and-evaluate-a-tiny-model) reloaded its checkpoint and returned held-out loss 5.5623. As an agent provider it produced invalid action JSON. The harness blocked the run before calling a tool.

| Walkthrough | What the run demonstrated |
| --- | --- |
| [Manual agent](docs/agent-platform-architecture.md) and [repository tools](docs/coding-agent-architecture.md) | A scripted request listed files and replayed with no side effects. A disposable workspace covered denied and approved replacements, a stale hash, and both passing and failing test results. |
| [Plain-text training](docs/training.md#plan-a-cpu-run) and [LoRA](docs/training.md#adapt-a-local-base-model) | The generated config and packing manifest agreed on 1,266 fitted vocabulary entries. A separate tiny local Transformers fixture completed ten LoRA updates, reloaded the adapter and generated text. |
| [Inference and export](docs/inference.md) | For `int add`, the checkpoint, full-precision GGUF, registered alias and ONNX produced identical 16-token deterministic continuations. Loopback health, models, completions, chat, streaming and metrics responded. |

The [roadmap](docs/roadmap.md#required-remaining-outcomes) tracks the open checks for useful coding quality, broader model compatibility, resource measurements, isolation and real GPU workloads.

## Foundation checks

OWNS: AGENTS.md, GATES.md, README.md, CHANGELOG.md, CONTRIBUTING.md, LICENSE.md, .gitignore, .python-version, .nvmrc, Dockerfile, .dockerignore, Makefile, docs/platform-audit.md, src/deskbison/**, tests/**, web/**

The original checks below cover the project contract, reproducibility, artifact formats and agent controls. Counts reflect the current test files.

- [x] G1: repository instructions define safe self-improvement, model-quality standards, and agent-harness boundaries
  CHECK: node -e "const fs=require('fs'); const s=fs.readFileSync('AGENTS.md','utf8'); for (const x of ['Self-improvement loop','Agent-platform safety','Definition of done']) if (!s.includes(x)) process.exit(1); console.log('agent ledger verification passed')"
  EXPECT: agent ledger verification passed
  EVIDENCE: The Node check printed the expected result.

- [x] G2: platform audit maps the current system, limitations, CPU strategy, and staged delivery plan
  CHECK: node -e "const fs=require('fs'); const s=fs.readFileSync('docs/platform-audit.md','utf8'); for (const x of ['Current architecture','Critical limitations','CPU quality strategy','Agent platform target','Delivery sequence']) if (!s.includes(x)) process.exit(1); console.log('platform audit verification passed')"
  EXPECT: platform audit verification passed
  EVIDENCE: The original check failed on two renamed headings. Restoring the audit terms made it pass.

- [x] G3: package and reproducibility files are present and frontend manifests are not ignored
  CHECK: node -e "const fs=require('fs'); for (const p of ['pyproject.toml','README.md','Dockerfile','Makefile','web/package.json','web/package-lock.json']) if (!fs.existsSync(p)) process.exit(1); const g=fs.readFileSync('.gitignore','utf8'); if (g.includes('\npackage.json\n') || g.includes('\npackage-lock.json\n')) process.exit(1); console.log('reproducibility foundation verification passed')"
  EXPECT: reproducibility foundation verification passed
  EVIDENCE: The Node check passed. Git tracks both web manifests and neither is ignored.

- [x] G4: generated caches and platform-specific build output are removed without deleting private source data
  EVIDENCE: The tracked-file review found no Python or Rust build caches, installed dependencies, model weights, run directories or saved conversation exports. The packaged Studio assets are intentional.

- [x] G5: current project checks are rerun and every failure is recorded honestly
  EVIDENCE: See the local results, CI baseline and strict-mode findings above.

- [x] G6: checkpoint and run manifests are written without changing legacy checkpoint loading
  CHECK: python -m pytest -q tests/test_artifacts.py tests/test_training_reliability.py
  EXPECT: 10 passed
  EVIDENCE: 10 passed, including read-only legacy artifact handling and a checkpoint round trip.

- [x] G7: task-suite checks preserve passed, failed, and errored cases in versioned reports
  CHECK: python -m pytest -q tests/test_task_suite.py tests/test_cli_evaluation.py
  EXPECT: 4 passed
  EVIDENCE: 4 passed, including malformed suite input and preservation of failed and errored cases.

- [x] G8: the complete Python quality gate remains green after Phase 1 integration
  CHECK: python -m ruff check .
  EXPECT: All checks passed!
  EVIDENCE: Ruff reported all checks passed.

- [ ] G9: coding-agent repository tools enforce schemas, workspace confinement, approvals, and bounded tests
  CHECK: python -m pytest -q tests/test_agent_harness.py tests/test_repository_tools.py tests/test_fim.py
  EXPECT: 11 passed with symlink support
  EVIDENCE: 10 passed and 1 skipped locally. Windows denied symlink creation. See the Linux workflow for platform coverage.
