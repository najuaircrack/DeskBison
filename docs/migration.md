# Move an existing project to DeskBison

DeskBison replaces the Latticekin product name and the Nanoforge implementation name. The Python distribution, import path and primary command now share the spelling `deskbison`. The change leaves your checkout, model files, indexes, runs and existing traces where they are.

## Update your Git remote

Run `git remote -v` in your existing checkout. If `origin` points to the former upstream repository, use the matching command below. For a fork, keep your own `origin` and change only the remote that tracks [DeskBison](https://github.com/najuaircrack/DeskBison), often named `upstream`.

**HTTPS**

```sh
git remote set-url origin https://github.com/najuaircrack/DeskBison.git
```

**SSH**

```sh
git remote set-url origin git@github.com:najuaircrack/DeskBison.git
```

Run `git remote -v` again to check the fetch and push URLs. Keep the existing directory name if other tools depend on it. Update any pinned repository URLs in your own scripts.

## Install from this checkout

Use a fresh Python 3.10–3.12 virtual environment if you already have the previous distribution installed. Both distributions own the same compatibility scripts, so installing them side by side can leave stale launchers. Follow the [activation steps](../README.md#quickstart), then run these commands from the repository root.

```sh
python -m pip install -e ".[serve,tui]"
python -m deskbison --help
deskbison validate-config --config configs/c-tiny.yaml
```

Add any optional extras you previously used. If you build the Rust extension, follow the [native instructions](../native/deskbison-tokenizers/README.md) in that same environment. Installing the `native` extra alone installs the build tool.

## Update integrations

| Previous interface | Preferred interface |
| --- | --- |
| `latticekin` or `nanoforge` | `deskbison` |
| `python -m nanoforge` | `python -m deskbison` |
| `from nanoforge import NanoforgeConfig` | `from deskbison import DeskBisonConfig` |
| `NanoforgeModel`, `NanoforgeBackbone`, `NanoforgeForCausalLM` | `DeskBisonModel`, `DeskBisonBackbone`, `DeskBisonForCausalLM` in `deskbison.model` |
| `nanoforge.plugins` | `deskbison.plugins` |
| `nanoforge_tokenizers` | `deskbison_tokenizers` |
| `LATTICEKIN_API_KEY` | `DESKBISON_API_KEY` |
| `NANOFORGE_MODEL_REGISTRY` | `DESKBISON_MODEL_REGISTRY` |
| `NANOFORGE_LOG_LEVEL` | `DESKBISON_LOG_LEVEL` |
| `NANOFORGE_NO_TUI` | `DESKBISON_NO_TUI` |

The old console scripts and Python imports continue to work. The import bridge shares class and registry objects with the current package. Both plugin groups are discovered. Register a plugin once under the new group. The serving API accepts the former model aliases and exposes compatibility metric names alongside the new names.

New environment variables take precedence. The former values are read when their replacements are unset. An explicit `--api-key-env` selects the requested variable. Remove stale variables when rotating credentials.

## Keep existing files intact

- **Training and Studio** use `runs/deskbison` as the default monitor directory. Pass `--run` with the previous directory to inspect an existing run. Keep explicitly configured dataset, tokenizer and checkpoint paths together.
- **Projects** accept manifest versions 1 and 2. The default trace location is `.deskbison/traces` beneath the workspace. Set `trace_dir: .latticekin/traces` to continue using an earlier location. Replay accepts the original trace file path. Studio still looks in `.latticekin/projects` as well as `.deskbison/projects`.
- **Browser tabs** migrate the old access token, selected job and agent run keys on first use. A current value wins if both exist. Clearing a value removes both keys. Chat refreshes its model selection from the running server.
- **Models and tokenizers** keep the default registry at `models/imports.json`. Readers accept historical built-in BPE tags, GGUF architecture and registry identifiers, ONNX sidecars and supported checkpoint configuration classes. Existing checkpoint array markers and tokenizer identity probes stay stable. Leave hashes and sidecars unchanged.

ONNX reloads that use a DeskBison or legacy tokenizer sidecar now include the same beginning-of-sequence token as native generation. Allow one token for it when planning the context budget. Earlier ONNX continuations may differ. Review the [inference examples](inference.md) when comparing old results.

Back up important artifacts before writing new versions. Older installations may reject new DeskBison format identifiers. For a rollback, use the previous checkout and environment with copies of the original artifacts. Never bypass checkpoint loading restrictions to make an unknown file load.

See the [CLI reference](cli.md) for current options and the [architecture overview](architecture.md) for format boundaries.
