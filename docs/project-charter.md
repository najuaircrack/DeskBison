# DeskBison project charter

DeskBison helps a developer answer two questions on their own machine. **What did my model learn? What did my agent do?** The project connects local data preparation, small language model training, adaptation, evaluation and an agent console. It is experimental.

## The first useful task

A developer opens a project, selects a local model and asks for a small change to a repository. They can see the context supplied to the model, review a proposed file replacement, approve or decline a fixed test run, and inspect a record of each decision. If the job fails, the developer should be able to tell whether the problem came from the model, the inputs, a permission, or a resource limit.

The [read-only example](../configs/project-example.yaml) demonstrates the permission and trace path with scripted actions. A dependable model-driven repair on unseen repositories is a separate [roadmap milestone](roadmap.md).

## Who uses it

| User | First outcome | What to measure |
| --- | --- | --- |
| Developer evaluating an agent | Inspect files and review a specific change | Correct edits, denied actions, test results and unrelated changes |
| Researcher adapting a local model | Compare a baseline with a tuned model on the same tasks | Held-out loss, case regressions, latency and memory |
| Learner exploring a transformer | Train a small model and reload it on CPU | Split integrity, label counts, checkpoint fidelity and sample output |

## Product commitments

1. **Local control.** Data, model sources and tools are explicit choices. Keep model downloads opt-in and servers on loopback by default. Personal memory needs an owner, purpose, scope, provenance, retention period and deletion path.
2. **Reviewable actions.** A model proposes a structured action. The executor checks the schema, remaining budget and project permissions. Writes and tests need a human decision. Cancellation and denial must remain visible.
3. **Reproducible experiments.** Retain source fingerprints, split groups, tokenizer identity, configuration and model origin. Report skipped records and unsupported settings. Preserve compatibility when names or formats change.
4. **Measured usefulness.** Start on a CPU with a bounded fixture. Compare repeatable tasks, generation failures, resource costs and held-out metrics. Document the machine and model behind each claim.
5. **One behavior across interfaces.** The CLI, terminal and Studio should report the same status and apply the same policy. A control in an interface is only useful when it reaches a working backend.

## Scope and limits

Use a suitable licensed base model for broad coding ability. Keep changing repository facts in selected context or retrieval. Consider supervised fine-tuning or LoRA when evaluations show a repeatable behavioral gap. Scratch training is useful for learning and narrow experiments, especially when the model and dataset are small enough to inspect.

DeskBison ships without pretrained weights. General coding quality, GPU throughput, full distributed recovery, sandboxing of untrusted code and public multi-user operation require separate evidence. The default project cannot approve its own changes or run arbitrary shell text. Proposed improvements go through review and repeatable tests.

## How to assess progress

Read the [runtime architecture](architecture.md) to locate the current implementation and the [roadmap](roadmap.md) for open work. The [platform audit](platform-audit.md) records why these priorities were chosen. The [contributor guide](../CONTRIBUTING.md) describes the checks required for a change.
