# DeskBison documentation

DeskBison is a local-first Python and PyTorch toolkit for training small language models, adapting an existing model, and running agents with explicit tool permissions.

Start with the [installation steps](../README.md#quickstart). Both examples below run on a CPU without downloading a model.

| First experiment | What to check |
| --- | --- |
| [Train and reload a tiny model](../README.md#train-and-evaluate-a-tiny-model) | Open `smoke-result.json` and check the training and validation token counts and held-out loss. |
| [Run a read-only agent](agent-platform-architecture.md#list-files-and-replay-the-run) | Read the file listing in the observation. Replay the trace to see the same decisions without executing tools again. |

## Work with models

- [Prepare your data](training.md#prepare-your-own-data) and check source splits, tokenization and supervised labels before training.
- Try [C infilling](c-tiny.md) to compare checkpoints or [chat training](nano_chat_quickstart.md) to see how assistant-only masking changes the targets.
- [Fine-tune a local base with LoRA](training.md#adapt-a-local-base-model) and verify the adapter after reloading it.
- [Generate text, export to GGUF or ONNX, and use the local API](inference.md). Check the format restrictions before choosing a runtime.

## Work with agents

Start with [a project manifest](agent-platform-architecture.md#create-a-project-for-your-workspace). Choose a workspace and provider, then set the allowed tools and budgets. You can use the same project from the [CLI, Studio or terminal](agent-platform-architecture.md#use-the-same-project-in-studio-or-the-terminal).

Before granting write or test permissions, read [how to review a file replacement or a test run](coding-agent-architecture.md#review-an-edit-or-test-run). A subprocess can access resources available to your account. Use a separate sandbox for untrusted code and [keep traces private](agent-platform-architecture.md#keep-traces-private).

## Reference and project status

| Need | Guide |
| --- | --- |
| Commands and defaults | [CLI reference](cli.md) · [Configuration fields](configuration.md) |
| An existing installation | [Git remotes, earlier names and saved files](migration.md) |
| Implementation details | [Runtime architecture](architecture.md) · [Native tokenizers](../native/deskbison-tokenizers/README.md) · [Studio](../web/README.md) |
| Results and limitations | [Verification ledger](../GATES.md) · [Roadmap](roadmap.md) · [Project charter](project-charter.md) |
| Maintenance | [Contributing](../CONTRIBUTING.md) · [Changelog](../CHANGELOG.md) · [Logo and name](brand.md) |
