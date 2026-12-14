<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/deskbison-dark.svg">
    <img src="docs/assets/deskbison.svg" alt="DeskBison" width="440">
  </picture>
</p>

<h1 align="center">Local AI agents and language model training</h1>

<p align="center">
  <a href="#quickstart">Quickstart</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="docs/training.md">Training</a> ·
  <a href="docs/agent-platform-architecture.md">Agents</a> ·
  <a href="docs/cli.md">CLI reference</a> ·
  <a href="docs/migration.md">Migration</a>
</p>

**DeskBison** is an experimental Python toolkit for training small language models, adapting a local base model, and running AI agents with explicit tool permissions. Inspect the data that went into a run, evaluate a checkpoint on held-out examples, and replay the decisions behind an agent action.

Both examples below run on a CPU with no model download. Bring your own compatible, licensed model for real coding tasks.

## Quickstart

Clone the repository or [update an existing checkout](docs/migration.md#update-your-git-remote).

```sh
git clone https://github.com/najuaircrack/DeskBison.git
cd DeskBison
```

From the repository root, create a virtual environment with **Python 3.10–3.12**. The base installation includes PyTorch. The `serve` and `tui` extras add the browser and terminal interfaces.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[serve,tui]"
```

**macOS or Linux**

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[serve,tui]"
```

### Train and evaluate a tiny model

```sh
deskbison validate-config --config configs/c-tiny.yaml
python scripts/run_smoke.py --out runs/public-smoke
```

The first command checks a sample configuration. The script creates its own smaller configuration, packs public C examples, trains for three steps, saves a checkpoint, and reloads it for evaluation. Look for `Smoke passed` and open `runs/public-smoke/smoke-result.json` to see training and validation token counts and held-out loss. Use a fresh output directory for each run.

### Try a read-only agent

```sh
deskbison agent-run --project configs/project-example.yaml --request "List up to eight YAML files" --actions configs/agent-actions.json
```

The [example project](configs/project-example.yaml) limits the workspace to `configs/`. The [scripted actions](configs/agent-actions.json) call the real file listing tool and return a fixed answer. Check `observations[0].output.files` for the listing. The result includes a `trace_path` relative to that workspace.

To inspect the run again, replace `RUN_ID` with the returned `run_id`. Replay reads recorded events without running the tools again.

```sh
deskbison agent-replay --trace configs/.deskbison/traces/RUN_ID.json
```

### Open DeskBison Studio

```sh
deskbison web --run runs/public-smoke/run --no-browser
```

Open [localhost on port 7860](http://127.0.0.1:7860) to inspect a run, browse artifacts, or open the **Agent** view. Stop the server with Ctrl+C. For a terminal session, run `deskbison tui --project configs/project-example.yaml` or `deskbison tui --run runs/public-smoke/run`.

## Where to go next

| Goal | Start here |
| --- | --- |
| Train on code or chat examples | [C infilling](docs/c-tiny.md) · [Chat quickstart](docs/nano_chat_quickstart.md) |
| Prepare your data or adapt a pretrained model with LoRA | [Training and evaluation](docs/training.md) |
| Generate text, export a checkpoint or call the local API | [Inference, GGUF, ONNX and serving](docs/inference.md) |
| Choose a provider, grant permissions, or inspect a trace | [Agent projects](docs/agent-platform-architecture.md) · [Repository tools](docs/coding-agent-architecture.md) |
| Look up a flag or configuration field | [CLI commands](docs/cli.md) · [Configuration](docs/configuration.md) |
| Upgrade an existing installation | [Migration guide](docs/migration.md) |
| Work on the code | [Architecture](docs/architecture.md) · [Contributing](CONTRIBUTING.md) · [Agent Scopeway](CONTRIBUTING.md#agent-scopeway) |
| Check project status | [Charter](docs/project-charter.md) · [Roadmap](docs/roadmap.md) · [Verified results](GATES.md) · [Changelog](CHANGELOG.md) |
| Use the DeskBison logo | [Logo files and usage](docs/brand.md) |

## Before using your own data

- Keep data, model weights, credentials, and traces out of version control. Inspect sources and licenses before training. Pattern filters can miss sensitive records.
- Start with read-only tools and keep Studio on loopback. A subprocess can enforce a deadline while still having access to your account's files and network. Run untrusted tests in a separate sandbox.
- A three-step run checks the pipeline. Measure task success, failure cases, memory, and latency on your target model and hardware before relying on the result.

DeskBison is released under the [MIT license](LICENSE.md).
