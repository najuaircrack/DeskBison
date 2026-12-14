# DeskBison changelog

See the [migration guide](docs/migration.md) for existing installations and the [verification ledger](GATES.md) for local results and open checks.

## Unreleased

### DeskBison name and documentation

- Moved the GitHub repository to [najuaircrack/DeskBison](https://github.com/najuaircrack/DeskBison). Added a [documentation index](docs/README.md), [instructions for existing clones](docs/migration.md#update-your-git-remote) and project links in both Python distributions.
- Renamed the Python distribution, package and primary command to `deskbison`. The native tokenizer extension is `deskbison_tokenizers`.
- Kept the `latticekin` and `nanoforge` launchers, legacy Python imports, plugin discovery, environment variables and readers for earlier artifacts. New projects save traces under `.deskbison/traces/`.
- Added an original [bison logo](docs/brand.md) for light and dark backgrounds and a matching Studio icon. Updated the browser title, navigation and migration of saved browser settings.
- Rewrote the [quickstart](README.md#quickstart), [training guide](docs/training.md) and [agent walkthrough](docs/agent-platform-architecture.md). Added a [local inference and export guide](docs/inference.md), a runnable read-only project with a JSON action sequence and regenerated CLI and configuration reference manuals.

### Training, Studio and packaging

- Corrected scientific-notation configuration parsing and the vocabulary size saved by `auto-train` when a tokenizer learns fewer entries than requested.
- Fixed generation history dimensions for imported models, beginning-of-sequence handling for native ONNX tokenizers and deadline handling on Windows. Exposed the existing JSON grammar and evaluation comparison options through the CLI.
- Separated packing manifests, artifact records, action arrays and evaluation reports in Studio catalogs. Split page bundles, distinguished loading from empty results and corrected horizontal overflow on narrow screens.
- Synchronized terminal results with their visible observations and made approval tests wait for the actual controls.
- Added the logo assets, example actions, Studio sources and locked development tools to the source archive. Excluded nested trace directories from source and container inputs.

### Developer tooling

- Kept PyO3's extension build setting in Maturin so Linux Rust tests can link against Python. The native module name and tokenizer formats are unchanged.
- Excluded root-level Codex conversation exports from Git and recorded the public example results in the [verification ledger](GATES.md).
- Added Agent Scopeway as a pinned root development dependency. Python and studio blueprints
  use existing source files. `npm run check` reports project, studio and UX checks separately.

### November correctness and release modernization

- Added a source-only Docker context and archive exclusions for private/runtime state, dependency
  extras for imported adaptation/serving/export, portable offline checks and Linux/Windows,
  web, locked Rust, package and container CI jobs. CI configuration is not remote-run evidence.
- Added newly authored public C/chat fixtures and matching configs, a CPU train/save/held-out-eval
  smoke command, actual source-archive/wheel-install checks, and refusal to overwrite fixture outputs.
- Corrected the broken MoE schema/FFN preset, inconsistent recipes and model-origin/algorithm/
  streaming claims. Config and CLI references are generated from runtime definitions.
- Recorded subsystem regression repairs and remaining hardware/model/product gates in the roadmap.

### Platform foundation

- Restored the package metadata, documentation, license, and repository hygiene rules that are
  required for a clean checkout.
- Added the platform audit describing the current transformer toolkit, the agent-platform gap,
  CPU quality strategy, and an evidence-driven delivery sequence.
- Added `AGENTS.md` as the repository instruction ledger for safe, self-improving work.
- Added Phase 1 artifact/run manifests and the `evaluate-suite` task evaluator with explicit
  exact-match, structured JSON, tool-call, and lexical grounding checks.
- Added the first coding-agent slice: bounded repository tools, structured tool schemas,
  approval/capability checks, budgets, cancellation, replay traces, and deterministic FIM data
  formatting for code-specialist training.
- Added the portable `c-tiny` CPU/FIM fixture direction with a synthetic C corpus, a reproducible preparation
  workflow, and honest smoke-test limitations. Corrected FIM formatting so suffix context appears
  before the middle target instead of training only on a continuation after the suffix marker;
  The current FIM path uses fixed-length sequences, internal missing spans and held-out source groups.
- Defined the Latticekin public goal, first coding/workspace-agent wedge, anti-goals, custom TUI
  harness state machine, and staged CPU/GPU architecture in `docs/project-charter.md` and
  `docs/agent-platform-architecture.md`. Added `latticekin` as the public CLI/distribution name
  while retaining `nanoforge` as a compatibility alias.
- Added the first functional harness-console slice: strict project manifests, explicit manual
  structured actions, manifest tool allowlists and budgets, read-only capability enforcement,
  symlink confinement for repository discovery, and a Textual Harness screen with live trace output.
