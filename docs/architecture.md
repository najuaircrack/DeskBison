# How DeskBison works

The `deskbison` Python package owns model execution, project policy and persisted formats. The CLI, Textual terminal and React Studio are three ways to reach those services. Start with [the public examples](../README.md#quickstart) to see their inputs and outputs.

## Follow a training run

| Boundary | Implementation | Evidence to inspect |
| --- | --- | --- |
| Configuration | [config.py](../src/deskbison/config.py) and [registry.py](../src/deskbison/registry.py) | Strictly validated options, selected component and fallback metadata |
| Ingestion | [data](../src/deskbison/data/) | Reader limits, schema detection, source fingerprints, rejected records and cleaning counts |
| Packing | [packing.py](../src/deskbison/data/packing.py) | Group assignments, token and label shards, tokenizer identity and masking counts |
| Model | [transformer.py](../src/deskbison/model/transformer.py) | Architecture, parameter count, task head and input length |
| Optimization | [trainer.py](../src/deskbison/training/trainer.py) | Step metrics, evaluation loss, elapsed time, memory and termination reason |
| Recovery | [checkpoint.py](../src/deskbison/training/checkpoint.py) and [artifacts.py](../src/deskbison/artifacts.py) | Checkpoint hashes, configuration, run manifest and parent identity where available |
| Evaluation | [evaluation](../src/deskbison/evaluation/) | Per-case status, suite fingerprint, resources and regressions |

A positive validation fraction requires distinct source groups. The packer keeps groups together and records the split. Zero means no validation set. For chat and completion tasks, inspect the counts of supervised and masked labels before spending time on training.

Byte and BPE tokenization have Python implementations. The [optional Rust extension](../native/deskbison-tokenizers/README.md) accelerates supported paths. Some container formats and BPE fitting require bounded in-memory data. Memory-mapped shards alone do not bound the entire process.

## Choose a model path

- **Native training** builds a compact PyTorch transformer with configurable attention, normalization, positions, feed-forward blocks and task heads. Grouped-query and multi-query attention reduce the number of key/value heads. Tied embeddings can reduce parameter count.
- **Imported adaptation** uses [training/pretrained.py](../src/deskbison/training/pretrained.py) for local Transformers supervised fine-tuning or LoRA. Preserve the base tokenizer and use disjoint evaluation examples. Exact optimizer and random-state resume for imported adaptation remains open.
- **Inference** uses [generation](../src/deskbison/generation/) for native sampling, streaming, cache management and constraints. [imports.py](../src/deskbison/imports.py) selects an adapter for external formats. Each adapter supports a specific set of generation controls.
- **Export** supports a restricted ONNX path. DeskBison GGUF files use a custom architecture for native reload. External GGUF inference through llama.cpp requires a compatible external model. Follow the [inference guide](inference.md) and check numerical agreement with the target runtime before relying on an export.

Portable reference implementations for chunked, paged, local sparse and periodic-global attention have focused tests. External FlashAttention depends on the installed kernel, device and dtype. The Mamba and RWKV options are experimental mixers. The Sophia-inspired optimizer uses an approximation. Review [configuration defaults](configuration.md) and [open hardware checks](roadmap.md) before comparing performance.

## Follow an agent request

```text
Project manifest + request + selected context
                 ↓
      Manual or model provider
                 ↓
      Decode a versioned action ─── final answer → finish
                 ↓
      Validate arguments and check budgets
                 ↓
      Apply capabilities and approval policy
                 ↓
      Execute or deny → observation → next step
```

[agent/project.py](../src/deskbison/agent/project.py) resolves the workspace and provider. [agent/harness.py](../src/deskbison/agent/harness.py) runs the loop. [agent/executor.py](../src/deskbison/agent/executor.py) enforces the tool contract. The harness records transitions in a redacted trace. Replay reconstructs control state without invoking the tools. Read the [project walkthrough](agent-platform-architecture.md) and [repository tool contract](coding-agent-architecture.md) before granting write access.

The [retrieval layer](../src/deskbison/rag/) stores chunk and embedder identities with indexes. An independent memory store tracks owner, scope, provenance, retention and training eligibility. Supplying a model does not automatically attach a personal index or authorize training on memory.

## Public interfaces and saved formats

- [cli.py](../src/deskbison/cli.py) defines the parser used to generate the [command reference](cli.md). [tui.py](../src/deskbison/tui.py) provides the interactive console and training monitor.
- [webapp.py](../src/deskbison/webapp.py) serves Studio and its workspace API. [server.py](../src/deskbison/server.py) handles model serving. Both use the [serving policy](../src/deskbison/serving.py). Keep them on loopback unless you have reviewed authentication, authorization, request limits and deployment isolation.
- [web/src](../web/src/) contains the editable frontend. Build it into `src/deskbison/web_dist/` before packaging. The [Studio guide](../web/README.md) covers that workflow.
- Supported checkpoints load through PyTorch's weights-only path with an explicit list of historical types. Unknown types fail. A successful integrity check cannot establish who created a file. Use trusted artifacts and keep their sidecars.
- The [migration guide](migration.md) lists compatibility names and storage locations. Older artifacts can lack provenance. Individual files may be published atomically while an entire multi-file run still needs consistency checks.

Run the [contributor checks](../CONTRIBUTING.md#verification) after changing an interface or a saved format.
