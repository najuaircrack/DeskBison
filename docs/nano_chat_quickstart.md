# Train a tiny chat model on CPU

Use twelve short, authored conversations to see how assistant-only supervision works. You can inspect the labels, train a model, reload it and try a prompt without downloading a base model. The small corpus makes it easy to audit the pipeline. Fluent dialogue needs substantially more capability.

Start from the [Python quickstart](../README.md#quickstart) and run the commands in the repository root. The [fixture generator](../scripts/make_public_fixtures.py) writes CC0 examples and requires a new directory. Keep this run separate from earlier experiments.

## Inspect the conversations

```sh
python scripts/make_public_fixtures.py --kind chat --out data/demo/public-chat
deskbison inspect-dataset --input data/demo/public-chat
deskbison validate-dataset --input data/demo/public-chat
deskbison profile-dataset --input data/demo/public-chat
deskbison tokenizer-report --input data/demo/public-chat --tokenizer byte
```

Expect 12 valid records with `messages`. The profile should identify chat data and recommend `assistant_only`. Review the role order and confirm each conversation includes a response worth learning.

## Pack the messages

```sh
deskbison prepare --input data/demo/public-chat --out data/packed/nano-chat-smoke --tokenizer byte --mode chat --loss-masking assistant_only --seq-len 128 --val-fraction 0.25 --no-progress
```

The packer cleans and deduplicates records, formats the turns and creates token and label shards. The model sees the prompt, while only the assistant targets contribute to the loss.

Inspect `data/packed/nano-chat-smoke/packing.manifest.json` before training. The [verified run](../GATES.md) had `status: complete` and the following counts.

| Check | Observed |
| --- | --- |
| `split.group_counts` | 10 training groups and 2 validation groups |
| `packing.train_tokens` and `packing.val_tokens` | 1,280 and 256 |
| `packing.masked_labels` and `packing.unmasked_labels` | 938 masked and 598 supervised |
| `packing.all_masked_sequences` | 0 |

Review `split.groups.jsonl` to confirm source separation. A small number of groups can yield a split different from the target fraction. If all labels are masked, check the role names, response lengths and truncation before continuing.

## Train, reload and chat

```sh
deskbison validate-config --config configs/nano-chat-smoke.yaml
deskbison profile-config --config configs/nano-chat-smoke.yaml
deskbison train --config configs/nano-chat-smoke.yaml --no-tui
deskbison evaluate --checkpoint runs/nano-chat-smoke/last.pt --data data/packed/nano-chat-smoke/val.bin --seq-len 128 --batches 5 --device cpu
deskbison chat --checkpoint runs/nano-chat-smoke/last.pt --deterministic --max-new-tokens 32
```

The [preset](../configs/nano-chat-smoke.yaml) starts from scratch with seed 42, a 260-ID byte vocabulary, 128-token sequences and 300 CPU steps. Try `What is a patch?` and press Enter on a blank line to exit.

One run returned held-out loss **3.0829**, perplexity **21.8218** and token accuracy **18.49%**. Its reply was incoherent. Deterministic decoding makes the behavior easier to reproduce. It cannot add knowledge the model lacks.

For useful dialogue, start with a licensed base model, preserve its chat template and evaluate held-out conversations. The [training guide](training.md) explains local LoRA adaptation. The [C infilling guide](c-tiny.md) shows how to compare two checkpoints on the same suite.
