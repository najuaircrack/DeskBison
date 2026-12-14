# Training and evaluating a language model with DeskBison

Start with one question you can test. A tiny run can tell you whether a checkpoint reloads. A held-out evaluation can tell you whether a specific adaptation helped. Use the same inputs, sampling settings and hardware for comparisons.

## Choose a starting point

| Goal | What you need | First result |
| --- | --- | --- |
| Check the installation | Python and the base package | [Three CPU updates and a reloaded checkpoint](../README.md#train-and-evaluate-a-tiny-model) |
| Understand code infilling | Twelve public C examples | [Two checkpoints and a task comparison](c-tiny.md) |
| Inspect supervised chat labels | Twelve public conversations | [Assistant-only masking and deterministic chat](nano_chat_quickstart.md) |
| Improve behavior on a narrow task | A compatible licensed local model and reviewed examples | [A supervised adapter](#adapt-a-local-base-model) |
| Train a small specialist from scratch | A curated corpus, matching tokenizer and compute budget | [A validated training configuration](#prepare-your-own-data) |

Use [the installation instructions](../README.md#quickstart) and run commands from the repository root. All examples use local paths. Create separate output directories for each experiment.

## Prepare your own data

Work on a reviewed copy. Check licenses, consent, personal information and duplicate sources before selecting training material. Exclude generated outputs and set aside a separate task set that will never be used to train the tokenizer or model.

```sh
deskbison inspect-dataset --input data/raw
deskbison validate-dataset --input data/raw
deskbison profile-dataset --input data/raw
```

Inspection shows fields, formats and record counts. Validation reports skipped and invalid records. Profiling suggests a mode and masking policy. Compare the suggestion with real examples, especially when roles or response fields vary between sources.

For a **plain-text** corpus, you can review a cleaned intermediate file before packing.

```sh
deskbison clean-dataset --input data/raw --out data/packed/review/clean.jsonl
deskbison validate-dataset --input data/packed/review/clean.jsonl
```

The cleaning command writes the destination file and removes exact duplicates by default. Keep a copy of the original group identifiers. Check their meaning after any conversion. For chat, completion and infilling tasks, preserve role boundaries, source groups and code indentation. The [packer](../src/deskbison/data/packing.py) applies cleaning and exact deduplication to structured inputs too.

### Plan a CPU run

For reviewed plain text, the following command fits a BPE tokenizer, packs the inputs and writes `configs/local-specialist.yaml`. Use a fresh name. `--no-train` lets you review the settings before optimization begins.

```sh
deskbison auto-train --input data/packed/review/clean.jsonl --name local-specialist --mode generative --tokenizer native-bpe --vocab-size 8000 --seq-len 512 --ram 8GB --max-steps 3 --no-train
deskbison tokenizer-report --input data/packed/review/clean.jsonl --tokenizer native-bpe --tokenizer-path data/tokenizers/local-specialist-bpe.json
deskbison validate-config --config configs/local-specialist.yaml
deskbison profile-config --config configs/local-specialist.yaml
```

This example limits training to three updates. Increase the step budget only after a successful checkpoint reload. The RAM preset and profile are estimates. Check the actual vocabulary size, unknown-token rate, typical tokens per document and the longest cases. Small corpora may yield fewer merges than requested. The generated configuration uses the fitted vocabulary size. The [native implementation](../native/deskbison-tokenizers/README.md) is optional. For a separately fitted tokenizer, run [`train-tokenizer`](cli.md#train-tokenizer) on training sources, then [`tokenizer-report`](cli.md#tokenizer-report) and [`prepare`](cli.md#prepare) with the same tokenizer file.

### Inspect the packing manifest

Open `packing.manifest.json` in the selected output directory. Check these fields before running a training job.

| Field | What to verify |
| --- | --- |
| `status`, `sources`, `dataset` | Packing finished with `complete`. Fingerprints, source counts and issues match the reviewed corpus. |
| `cleaning`, `filtering`, `governance_counts` | Every rejection has a plausible reason. Pattern matching alone cannot guarantee privacy. |
| `tokenizer`, `sequence_length`, `mode`, `loss_masking` | Tokenizer and objective match the [configuration](configuration.md). Fixed sequences fit the model's context window. |
| `split` and `split.groups.jsonl` | Record the seed, check whole-group separation and review the actual counts. |
| `packing` | Check train and validation tokens, `unmasked_labels`, `masked_labels` and `all_masked_sequences`. Investigate missing supervision. |

A positive validation fraction needs at least two distinct source groups. Zero requests training data only. For code, group by repository or snapshot. Keep an independent evaluation set for claims about generalization. Preserve label files, shard indexes and hashes alongside the token files.

### Train and measure

After confirming the generated paths and budgets, run the following from the same checkout.

```sh
deskbison train --config configs/local-specialist.yaml --no-tui
deskbison evaluate --checkpoint runs/local-specialist/last.pt --data data/packed/local-specialist/val.bin --seq-len 512 --batches 20 --device cpu
```

Use `deskbison tui --run runs/local-specialist` or `deskbison web --run runs/local-specialist` with the corresponding extra to follow progress. Save the YAML, seed, metrics, checkpoint sidecars and data identities together. If the model exceeds memory, reduce microbatch size and use accumulation to preserve the effective batch. Recheck sequence length and data packing before changing context size.

## Adapt a local base model

Choose a compatible Transformers model and tokenizer that you have permission to adapt. Place them under `models/local-coding-base/` or change `source` in a local copy of the [LoRA configuration](../configs/pretrained-lora-example.json). Keep network access off for a local run. The output directory must be empty.

```sh
python -m pip install -e ".[pretrained]"
python scripts/make_public_fixtures.py --kind sft --out data/demo/public-sft
deskbison adapt --config configs/pretrained-lora-example.json
```

The template sets a ten-step CPU budget, seed 42 and a five-minute limit. The public fixtures contain disjoint training and validation prompts with `prompt` and `response` fields. For your own task, measure the base model first, preserve its tokenizer and chat template, and repeat the same cases after loading the adapter.

Open `runs/public-lora/adaptation.manifest.json`. Check `status`, `completed_updates`, `reload_verified`, the base and tokenizer fingerprints, and `evaluation.held_out_loss`. Keep the original base model available at the configured path. The adapter depends on it. To try the saved adapter, run this command from the same workspace.

```sh
deskbison generate --model runs/public-lora --device cpu --prompt "What is a patch?" --deterministic --max-new-tokens 16
```

Compare the result with the same prompt and options using `--model models/local-coding-base`. A successful reload verifies that DeskBison can reconstruct the saved model. Use separate held-out tasks to judge whether its answers improved.

[The adaptation module](../src/deskbison/training/pretrained.py) supports supervised fine-tuning and LoRA. Exact optimizer and random-state resume for imported adaptation remains open. QLoRA needs its own extra and suitable hardware. Keep frequently changing facts in selected context or retrieval.

## Decide whether a model improved

1. Compare loss and token accuracy on held-out data using the same tokenizer, masking policy and evaluation seed.
2. Keep fixed prompts and inspect completions. Log time to first token, throughput, peak process memory, device memory when available and model size.
3. Use [the checkpoint comparison walkthrough](c-tiny.md#4-check-behavior-across-checkpoints) to inspect scores, regressions and individual failures. Reports can include prompts, outputs and evidence, so keep them private.
4. For an agent, check malformed actions, denied permissions, stale edits, test failures, multi-turn recovery and citations. A valid JSON response gives no assurance that an action is appropriate. Review [the repository workflow](coding-agent-architecture.md) before enabling effects.

Use the [inference guide](inference.md) to generate a completion, reload an export or serve a trained checkpoint locally. Read the [verification ledger](../GATES.md) for measured example results and the [roadmap](roadmap.md) for the remaining hardware and quality checks.
