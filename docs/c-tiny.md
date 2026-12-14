# Train a tiny C infilling model on CPU

This experiment teaches a small transformer to predict missing spans in twelve short C functions. It exercises preprocessing, checkpoint reload and task evaluation in 300 training steps. For a three-step check, use the [README quickstart](../README.md#train-and-evaluate-a-tiny-model).

Activate the [Python environment](../README.md#quickstart) and run each block from the repository root. Use new data, run and report directories. The [fixture generator](../scripts/make_public_fixtures.py) writes CC0 examples and refuses to overwrite its output directory.

## 1. Inspect the examples

```sh
python scripts/make_public_fixtures.py --kind c --out data/demo/public-c-tiny
deskbison inspect-dataset --input data/demo/public-c-tiny
deskbison validate-dataset --input data/demo/public-c-tiny
deskbison profile-dataset --input data/demo/public-c-tiny
deskbison tokenizer-report --input data/demo/public-c-tiny --tokenizer byte
```

Expect 12 valid records. Inspect their source groups and code fields. Fill-in-the-middle (FIM) moves an internal span to the end of each example so the model sees both sides of the gap.

```text
<|fim_prefix|>prefix<|fim_suffix|>suffix<|fim_middle|>missing span
```

The fixture uses a vocabulary of 260 IDs. Each marker is a sequence of bytes. For a code specialist, verify dedicated marker IDs and evaluate the model on unseen repositories.

## 2. Pack and check the split

```sh
deskbison prepare --input data/demo/public-c-tiny --out data/packed/c-tiny --tokenizer byte --mode fim --loss-masking none --seq-len 128 --val-fraction 0.25 --no-progress
```

Preparation cleans and deduplicates the examples. Open `data/packed/c-tiny/packing.manifest.json` and check `status`, `split.group_counts` and `packing.unmasked_labels`. Each group in `split.groups.jsonl` belongs to one split. The requested fraction is a target because whole groups stay together.

The verified run produced 10 training groups and 2 validation groups, 3,072 training tokens and 768 validation tokens. There were 3,096 supervised labels and 744 masked labels. With `--loss-masking none` the model learns the full formatted sequence, including the context. Padding still has no loss target.

## 3. Train and evaluate

```sh
deskbison validate-config --config configs/c-tiny.yaml
deskbison profile-config --config configs/c-tiny.yaml
deskbison train --config configs/c-tiny.yaml --no-tui
deskbison evaluate --checkpoint runs/c-tiny/last.pt --data data/packed/c-tiny/val.bin --seq-len 128 --batches 5 --device cpu
```

The [preset](../configs/c-tiny.yaml) uses three layers, four attention heads, two key/value heads and training seed 42. Look for `step-150.pt` and `last.pt` under `runs/c-tiny/`. Keep checkpoint sidecars and packed label files with their data.

On the [recorded CPU run](../GATES.md), the final evaluation returned loss **1.9050**, perplexity **6.7196** and token accuracy **65.34%**. Five sampled batches can revisit tokens in the small validation set. These metrics describe next-token prediction on this fixture.

## 4. Check behavior across checkpoints

```sh
deskbison evaluate-suite --suite configs/evals/smoke.jsonl --checkpoint runs/c-tiny/step-150.pt --out reports/evaluations/earlier --device cpu
deskbison evaluate-suite --suite configs/evals/smoke.jsonl --checkpoint runs/c-tiny/last.pt --out reports/evaluations/c-tiny --device cpu
deskbison compare-evaluations reports/evaluations/earlier/report.json reports/evaluations/c-tiny/report.json
```

Both checkpoints scored **0 of 4** on the [general task suite](../configs/evals/smoke.jsonl). All four cases executed. The model missed the exact answer, JSON, tool call and citation checks. A zero change in pass rate can satisfy a regression threshold even when neither checkpoint answers correctly.

For a useful C evaluation, hold out entire repositories or snapshots, test whether completions compile, and run reviewed correctness tests in an isolated environment. See [training and evaluation](training.md) for adaptation and [the chat experiment](nano_chat_quickstart.md) for assistant-only supervision.
