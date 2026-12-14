# DeskBison CLI reference

Run `deskbison COMMAND --help` to see the options for one command.
The same commands work with `python -m deskbison`. Start with the [quickstart](../README.md#quickstart),
[training guide](training.md) or [agent walkthrough](agent-platform-architecture.md).

Generated from the argument parser by `python scripts/generate_cli_docs.py`. Verify with `--check`.

## Main command

```text
usage: deskbison [-h]
                 {params,registries,validate-config,new-config,auto-train,import,train-tokenizer,prepare,rag-index,inspect-dataset,validate-dataset,profile-dataset,clean-dataset,deduplicate-dataset,convert-dataset,tokenizer-status,tokenizer-report,benchmark-tokenizer,train,adapt,pipeline,pretrain,dpo,distill,tui,agent-run,agent-replay,web,generate,chat,serve,export,benchmark,profile-config,evaluate,evaluate-suite,compare-evaluations}
                 ...

DeskBison trains and evaluates language models and runs AI agents locally.

positional arguments:
  {params,registries,validate-config,new-config,auto-train,import,train-tokenizer,prepare,rag-index,inspect-dataset,validate-dataset,profile-dataset,clean-dataset,deduplicate-dataset,convert-dataset,tokenizer-status,tokenizer-report,benchmark-tokenizer,train,adapt,pipeline,pretrain,dpo,distill,tui,agent-run,agent-replay,web,generate,chat,serve,export,benchmark,profile-config,evaluate,evaluate-suite,compare-evaluations}
    params              Estimate model parameter count.
    registries          List registered DeskBison component keys.
    validate-config     Load a config and validate registry-backed keys.
    new-config          Interactively create a CPU-friendly training config.
    auto-train          Train tokenizer, prepare data, write config, and train
                        in one command.
    import              Register an external GGUF, ONNX, SafeTensors, or
                        HuggingFace model.
    train-tokenizer     Train a BPE, WordPiece, or SentencePiece tokenizer.
    prepare             Pack raw text/code/JSONL into train.bin and val.bin.
    rag-index           Build a RAG vector index from documents.
    inspect-dataset     Inspect formats, fields, and warnings for input data.
    validate-dataset    Validate readable text records before tokenization or
                        packing.
    profile-dataset     Detect mode, text columns, and loss masking by
                        inspecting structure.
    clean-dataset       Clean, normalize, and deduplicate inputs into JSONL.
    deduplicate-dataset
                        Deduplicate inputs into cleaned JSONL.
    convert-dataset     Convert structured inputs to txt or JSONL text
                        records.
    tokenizer-status    Show native tokenizer acceleration status.
    tokenizer-report    Measure tokenizer compression and vocabulary usage.
    benchmark-tokenizer
                        Benchmark tokenizer throughput and memory use.
    train               Train from YAML config.
    adapt               Adapt a local pretrained model using full, LoRA or
                        CUDA QLoRA training.
    pipeline            Run a multi-stage training recipe (e.g. pretrain ->
                        SFT -> DPO).
    pretrain            Pretrain a base model on raw text (mode=pretrain, no
                        loss masking).
    dpo                 Fine-tune with Direct Preference Optimization.
    distill             Train a student model with knowledge distillation from
                        a teacher.
    tui                 Open the training monitor and agent console.
    agent-run           Run a bounded project agent with explicit tool
                        approvals.
    agent-replay        Reconstruct a saved trace without applying side
                        effects.
    web                 Start DeskBison Studio on a local FastAPI server.
    generate            Generate one completion.
    chat                Interactive chat.
    serve               Run the FastAPI inference server.
    export              Export model to GGUF (binary) or ONNX format.
    benchmark           Benchmark forward pass throughput.
    profile-config      Estimate params, FLOPs, and memory from config.
    evaluate            Evaluate checkpoint loss, perplexity, and token
                        accuracy.
    evaluate-suite      Evaluate a model against a JSONL task suite.
    compare-evaluations
                        Compare matching task reports and exit 1 on
                        regressions.

options:
  -h, --help            show this help message and exit
```

## adapt

```text
usage: deskbison adapt [-h] --config CONFIG

options:
  -h, --help       show this help message and exit
  --config CONFIG  Pretrained adaptation JSON config.
```

## agent-replay

```text
usage: deskbison agent-replay [-h] --trace TRACE

options:
  -h, --help     show this help message and exit
  --trace TRACE
```

## agent-run

```text
usage: deskbison agent-run [-h] --project PROJECT --request REQUEST
                           [--actions ACTIONS]

options:
  -h, --help         show this help message and exit
  --project PROJECT  Versioned project YAML manifest.
  --request REQUEST
  --actions ACTIONS  JSON action array, required for the manual provider.
```

## auto-train

```text
usage: deskbison auto-train [-h] --input INPUT [INPUT ...] --name NAME
                            [--mode {auto,generative,chat,instruct,completion,code,fim,reasoning}]
                            [--loss-masking {auto,none,assistant-only,assistant_only,completion-only,completion_only,partial}]
                            [--tokenizer {byte,byte-native,bpe,native-bpe,python-bpe,wordpiece,sentencepiece,unigram}]
                            [--tokenizer-path TOKENIZER_PATH]
                            [--vocab-size VOCAB_SIZE]
                            [--min-frequency MIN_FREQUENCY]
                            [--text-key TEXT_KEY] [--text-column TEXT_COLUMN]
                            [--seq-len SEQ_LEN]
                            [--tokenizer-batch-size TOKENIZER_BATCH_SIZE]
                            [--val-fraction VAL_FRACTION]
                            [--min-chars MIN_CHARS]
                            [--max-records MAX_RECORDS]
                            [--inspect-limit INSPECT_LIMIT]
                            [--ram {4GB,8GB,16GB,32GB+}]
                            [--speed {fast/small,balanced,slow/large}]
                            [--max-steps MAX_STEPS] [--packed-dir PACKED_DIR]
                            [--config-out CONFIG_OUT] [--no-progress]
                            [--no-train]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --name NAME
  --mode {auto,generative,chat,instruct,completion,code,fim,reasoning}
  --loss-masking {auto,none,assistant-only,assistant_only,completion-only,completion_only,partial}
  --tokenizer {byte,byte-native,bpe,native-bpe,python-bpe,wordpiece,sentencepiece,unigram}
  --tokenizer-path TOKENIZER_PATH
  --vocab-size VOCAB_SIZE
  --min-frequency MIN_FREQUENCY
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
  --seq-len SEQ_LEN
  --tokenizer-batch-size TOKENIZER_BATCH_SIZE
  --val-fraction VAL_FRACTION
  --min-chars MIN_CHARS
  --max-records MAX_RECORDS
  --inspect-limit INSPECT_LIMIT
  --ram {4GB,8GB,16GB,32GB+}
  --speed {fast/small,balanced,slow/large}
  --max-steps MAX_STEPS
  --packed-dir PACKED_DIR
  --config-out CONFIG_OUT
  --no-progress
  --no-train            Run tokenizer/config/data prep only.
```

## benchmark

```text
usage: deskbison benchmark [-h] --config CONFIG [--batch-size BATCH_SIZE]
                           [--steps STEPS] [--device DEVICE]

options:
  -h, --help            show this help message and exit
  --config CONFIG
  --batch-size BATCH_SIZE
  --steps STEPS
  --device DEVICE
```

## benchmark-tokenizer

```text
usage: deskbison benchmark-tokenizer [-h] --input INPUT [INPUT ...]
                                     [--tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}]
                                     [--tokenizer-path TOKENIZER_PATH]
                                     [--text-key TEXT_KEY]
                                     [--text-column TEXT_COLUMN]
                                     [--limit LIMIT] [--batch-size BATCH_SIZE]
                                     [--add-bos] [--add-eos]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}
  --tokenizer-path TOKENIZER_PATH
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
  --limit LIMIT
  --batch-size BATCH_SIZE
  --add-bos
  --add-eos
```

## chat

```text
usage: deskbison chat [-h] [--checkpoint CHECKPOINT] [--model MODEL]
                      [--allow-network] [--prompt PROMPT] [--device DEVICE]
                      [--max-new-tokens MAX_NEW_TOKENS]
                      [--mode {balanced,chat,creative,coding,deterministic,low_memory,high_quality}]
                      [--temperature TEMPERATURE] [--top-k TOP_K]
                      [--top-p TOP_P] [--min-p MIN_P]
                      [--repetition-penalty REPETITION_PENALTY]
                      [--frequency-penalty FREQUENCY_PENALTY]
                      [--presence-penalty PRESENCE_PENALTY]
                      [--no-repeat-ngram-size NO_REPEAT_NGRAM_SIZE]
                      [--deterministic] [--no-repetition-stop]
                      [--repetition-window REPETITION_WINDOW]
                      [--repetition-threshold REPETITION_THRESHOLD]
                      [--stop-token STOP_TOKEN] [--system SYSTEM]
                      [--facts FACTS] [--facts-threshold FACTS_THRESHOLD]
                      [--mirostat] [--mirostat-version {1,2}]
                      [--mirostat-tau MIROSTAT_TAU]
                      [--mirostat-eta MIROSTAT_ETA]
                      [--sampler {top_k_top_p,mirostat,beam,contrastive}]
                      [--beams BEAMS] [--length-penalty LENGTH_PENALTY]
                      [--contrastive-alpha CONTRASTIVE_ALPHA]
                      [--contrastive-top-k CONTRASTIVE_TOP_K]

options:
  -h, --help            show this help message and exit
  --checkpoint CHECKPOINT
  --model MODEL         Imported model name or external model path/HuggingFace
                        id.
  --allow-network       Permit downloading an imported model.
  --prompt PROMPT
  --device DEVICE
  --max-new-tokens MAX_NEW_TOKENS
  --mode {balanced,chat,creative,coding,deterministic,low_memory,high_quality}
  --temperature TEMPERATURE
  --top-k TOP_K
  --top-p TOP_P
  --min-p MIN_P
  --repetition-penalty REPETITION_PENALTY
  --frequency-penalty FREQUENCY_PENALTY
  --presence-penalty PRESENCE_PENALTY
  --no-repeat-ngram-size NO_REPEAT_NGRAM_SIZE
  --deterministic
  --no-repetition-stop
  --repetition-window REPETITION_WINDOW
  --repetition-threshold REPETITION_THRESHOLD
  --stop-token STOP_TOKEN
  --system SYSTEM       System prompt for chat mode (overrides the default).
  --facts FACTS         Path to a personal-facts RAG index (built from a
                        question->answer facts file; see docs). When set,
                        personal questions are answered from the facts KB
                        before the model.
  --facts-threshold FACTS_THRESHOLD
                        Minimum retrieval similarity to answer from facts
                        (else defer to the model).
  --mirostat
  --mirostat-version {1,2}
  --mirostat-tau MIROSTAT_TAU
  --mirostat-eta MIROSTAT_ETA
  --sampler {top_k_top_p,mirostat,beam,contrastive}
  --beams BEAMS
  --length-penalty LENGTH_PENALTY
  --contrastive-alpha CONTRASTIVE_ALPHA
  --contrastive-top-k CONTRASTIVE_TOP_K
```

## clean-dataset

```text
usage: deskbison clean-dataset [-h] --input INPUT [INPUT ...] --out OUT
                               [--text-key TEXT_KEY]
                               [--text-column TEXT_COLUMN]
                               [--min-chars MIN_CHARS] [--max-chars MAX_CHARS]
                               [--collapse-whitespace] [--no-deduplicate]
                               [--near-deduplicate] [--language LANGUAGE]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
  --min-chars MIN_CHARS
  --max-chars MAX_CHARS
  --collapse-whitespace
  --no-deduplicate
  --near-deduplicate
  --language LANGUAGE
```

## compare-evaluations

```text
usage: deskbison compare-evaluations [-h] baseline candidates [candidates ...]

positional arguments:
  baseline    Baseline report JSON file.
  candidates  One to 31 candidate reports from the same suite.

options:
  -h, --help  show this help message and exit
```

## convert-dataset

```text
usage: deskbison convert-dataset [-h] --input INPUT [INPUT ...] --out OUT
                                 [--format {txt,jsonl}] [--text-key TEXT_KEY]
                                 [--text-column TEXT_COLUMN]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --format {txt,jsonl}
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
```

## deduplicate-dataset

```text
usage: deskbison deduplicate-dataset [-h] --input INPUT [INPUT ...] --out OUT
                                     [--text-key TEXT_KEY]
                                     [--text-column TEXT_COLUMN]
                                     [--min-chars MIN_CHARS]
                                     [--max-chars MAX_CHARS]
                                     [--collapse-whitespace]
                                     [--near-deduplicate]
                                     [--language LANGUAGE]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
  --min-chars MIN_CHARS
  --max-chars MAX_CHARS
  --collapse-whitespace
  --near-deduplicate
  --language LANGUAGE
```

## distill

```text
usage: deskbison distill [-h] --config CONFIG [--teacher TEACHER]

options:
  -h, --help         show this help message and exit
  --config CONFIG    Training config YAML (set teacher_checkpoint inside, or
                     use --teacher).
  --teacher TEACHER  Override config.training.teacher_checkpoint.
```

## dpo

```text
usage: deskbison dpo [-h] --config CONFIG --data DATA [--beta BETA]
                     [--reference REFERENCE]

options:
  -h, --help            show this help message and exit
  --config CONFIG       Training config YAML.
  --data DATA           JSONL file with 'chosen' and 'rejected' fields.
  --beta BETA           KL regularisation coefficient (default 0.1).
  --reference REFERENCE
                        Optional separate reference checkpoint (default:
                        frozen copy of initial policy).
```

## evaluate

```text
usage: deskbison evaluate [-h] --checkpoint CHECKPOINT --data DATA
                          [--seq-len SEQ_LEN] [--batches BATCHES]
                          [--device DEVICE]

options:
  -h, --help            show this help message and exit
  --checkpoint CHECKPOINT
  --data DATA
  --seq-len SEQ_LEN
  --batches BATCHES
  --device DEVICE
```

## evaluate-suite

```text
usage: deskbison evaluate-suite [-h] --suite SUITE
                                (--checkpoint CHECKPOINT | --model MODEL)
                                --out OUT [--device DEVICE] [--seed SEED]
                                [--allow-network]

options:
  -h, --help            show this help message and exit
  --suite SUITE         JSONL task suite.
  --checkpoint CHECKPOINT
                        DeskBison checkpoint path.
  --model MODEL         Imported model name, path, or HuggingFace id.
  --out OUT             Output directory or report.json path.
  --device DEVICE
  --seed SEED
  --allow-network       Permit downloading an imported model.
```

## export

```text
usage: deskbison export [-h] --checkpoint CHECKPOINT --out OUT --format
                        {onnx,gguf} [--device DEVICE] [--dtype {f32,f16}]

options:
  -h, --help            show this help message and exit
  --checkpoint CHECKPOINT
  --out OUT
  --format {onnx,gguf}
  --device DEVICE
  --dtype {f32,f16}     Tensor dtype for GGUF export.
```

## generate

```text
usage: deskbison generate [-h] [--grammar {json}] [--checkpoint CHECKPOINT]
                          [--model MODEL] [--allow-network] [--prompt PROMPT]
                          [--device DEVICE] [--max-new-tokens MAX_NEW_TOKENS]
                          [--mode {balanced,chat,creative,coding,deterministic,low_memory,high_quality}]
                          [--temperature TEMPERATURE] [--top-k TOP_K]
                          [--top-p TOP_P] [--min-p MIN_P]
                          [--repetition-penalty REPETITION_PENALTY]
                          [--frequency-penalty FREQUENCY_PENALTY]
                          [--presence-penalty PRESENCE_PENALTY]
                          [--no-repeat-ngram-size NO_REPEAT_NGRAM_SIZE]
                          [--deterministic] [--no-repetition-stop]
                          [--repetition-window REPETITION_WINDOW]
                          [--repetition-threshold REPETITION_THRESHOLD]
                          [--stop-token STOP_TOKEN] [--system SYSTEM]
                          [--facts FACTS] [--facts-threshold FACTS_THRESHOLD]
                          [--mirostat] [--mirostat-version {1,2}]
                          [--mirostat-tau MIROSTAT_TAU]
                          [--mirostat-eta MIROSTAT_ETA]
                          [--sampler {top_k_top_p,mirostat,beam,contrastive}]
                          [--beams BEAMS] [--length-penalty LENGTH_PENALTY]
                          [--contrastive-alpha CONTRASTIVE_ALPHA]
                          [--contrastive-top-k CONTRASTIVE_TOP_K]

options:
  -h, --help            show this help message and exit
  --grammar {json}      Constrain JSON syntax on a native byte-tokenizer
                        checkpoint.
  --checkpoint CHECKPOINT
  --model MODEL         Imported model name or external model path/HuggingFace
                        id.
  --allow-network       Permit downloading an imported model.
  --prompt PROMPT
  --device DEVICE
  --max-new-tokens MAX_NEW_TOKENS
  --mode {balanced,chat,creative,coding,deterministic,low_memory,high_quality}
  --temperature TEMPERATURE
  --top-k TOP_K
  --top-p TOP_P
  --min-p MIN_P
  --repetition-penalty REPETITION_PENALTY
  --frequency-penalty FREQUENCY_PENALTY
  --presence-penalty PRESENCE_PENALTY
  --no-repeat-ngram-size NO_REPEAT_NGRAM_SIZE
  --deterministic
  --no-repetition-stop
  --repetition-window REPETITION_WINDOW
  --repetition-threshold REPETITION_THRESHOLD
  --stop-token STOP_TOKEN
  --system SYSTEM       System prompt for chat mode (overrides the default).
  --facts FACTS         Path to a personal-facts RAG index (built from a
                        question->answer facts file; see docs). When set,
                        personal questions are answered from the facts KB
                        before the model.
  --facts-threshold FACTS_THRESHOLD
                        Minimum retrieval similarity to answer from facts
                        (else defer to the model).
  --mirostat
  --mirostat-version {1,2}
  --mirostat-tau MIROSTAT_TAU
  --mirostat-eta MIROSTAT_ETA
  --sampler {top_k_top_p,mirostat,beam,contrastive}
  --beams BEAMS
  --length-penalty LENGTH_PENALTY
  --contrastive-alpha CONTRASTIVE_ALPHA
  --contrastive-top-k CONTRASTIVE_TOP_K
```

## import

```text
usage: deskbison import [-h] --model MODEL --name NAME [--tokenizer TOKENIZER]
                        [--backend {llama_cpp,transformers,onnxruntime,safetensors}]
                        [--replace]

options:
  -h, --help            show this help message and exit
  --model MODEL
  --name NAME
  --tokenizer TOKENIZER
                        Optional tokenizer path/name for ONNX or custom
                        imports.
  --backend {llama_cpp,transformers,onnxruntime,safetensors}
  --replace             Explicitly replace an existing model alias.
```

## inspect-dataset

```text
usage: deskbison inspect-dataset [-h] --input INPUT [INPUT ...]
                                 [--text-key TEXT_KEY] [--limit LIMIT]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --text-key TEXT_KEY
  --limit LIMIT
```

## new-config

```text
usage: deskbison new-config [-h] [--out OUT]

options:
  -h, --help  show this help message and exit
  --out OUT
```

## params

```text
usage: deskbison params [-h] --config CONFIG

options:
  -h, --help       show this help message and exit
  --config CONFIG
```

## pipeline

```text
usage: deskbison pipeline [-h] --config CONFIG [--output-dir OUTPUT_DIR]

options:
  -h, --help            show this help message and exit
  --config CONFIG       Recipe YAML (see configs/recipes/).
  --output-dir OUTPUT_DIR
                        Override the recipe's output_dir.
```

## prepare

```text
usage: deskbison prepare [-h] --input INPUT [INPUT ...] --out OUT
                         [--tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}]
                         [--tokenizer-path TOKENIZER_PATH]
                         [--val-fraction VAL_FRACTION] [--code-only]
                         [--jsonl-text-key JSONL_TEXT_KEY]
                         [--mode {auto,generative,chat,instruct,completion,code,fim,reasoning,hybrid}]
                         [--loss-masking {auto,none,assistant-only,assistant_only,completion-only,completion_only,partial}]
                         [--tokenizer-batch-size TOKENIZER_BATCH_SIZE]
                         [--seq-len SEQ_LEN] [--min-chars MIN_CHARS]
                         [--no-progress] [--text-column TEXT_COLUMN]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}
  --tokenizer-path TOKENIZER_PATH
  --val-fraction VAL_FRACTION
  --code-only
  --jsonl-text-key JSONL_TEXT_KEY
  --mode {auto,generative,chat,instruct,completion,code,fim,reasoning,hybrid}
  --loss-masking {auto,none,assistant-only,assistant_only,completion-only,completion_only,partial}
  --tokenizer-batch-size TOKENIZER_BATCH_SIZE
  --seq-len SEQ_LEN
  --min-chars MIN_CHARS
  --no-progress
  --text-column TEXT_COLUMN
                        Structured text column(s) to use. Can be repeated.
```

## pretrain

```text
usage: deskbison pretrain [-h] --config CONFIG [--steps STEPS]
                          [--resume RESUME]

options:
  -h, --help       show this help message and exit
  --config CONFIG
  --steps STEPS    Override max_steps.
  --resume RESUME  Resume model weights from a checkpoint.
```

## profile-config

```text
usage: deskbison profile-config [-h] --config CONFIG [--batch-size BATCH_SIZE]
                                [--seq-len SEQ_LEN]
                                [--bytes-per-param BYTES_PER_PARAM]

options:
  -h, --help            show this help message and exit
  --config CONFIG
  --batch-size BATCH_SIZE
  --seq-len SEQ_LEN
  --bytes-per-param BYTES_PER_PARAM
```

## profile-dataset

```text
usage: deskbison profile-dataset [-h] --input INPUT [INPUT ...]
                                 [--text-key TEXT_KEY] [--limit LIMIT]
                                 [--json]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --text-key TEXT_KEY
  --limit LIMIT
  --json                Emit the full profile as JSON.
```

## rag-index

```text
usage: deskbison rag-index [-h] --input INPUT [INPUT ...] --out OUT
                           [--backend {tfidf,model,sentence-transformers}]
                           [--checkpoint CHECKPOINT] [--device DEVICE]
                           [--st-model ST_MODEL]
                           [--max-chunk-chars MAX_CHUNK_CHARS]
                           [--overlap-chars OVERLAP_CHARS]
                           [--text-key TEXT_KEY] [--text-column TEXT_COLUMN]
                           [--batch-size BATCH_SIZE] [--max-docs MAX_DOCS]
                           [--idf-fit-limit IDF_FIT_LIMIT]
                           [--vocab-size VOCAB_SIZE] [--no-progress]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --backend {tfidf,model,sentence-transformers}
  --checkpoint CHECKPOINT
                        Checkpoint path (required for --backend model).
  --device DEVICE
  --st-model ST_MODEL
  --max-chunk-chars MAX_CHUNK_CHARS
  --overlap-chars OVERLAP_CHARS
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
                        Structured text column(s) to use. Can be repeated.
  --batch-size BATCH_SIZE
  --max-docs MAX_DOCS
  --idf-fit-limit IDF_FIT_LIMIT
  --vocab-size VOCAB_SIZE
  --no-progress
```

## registries

```text
usage: deskbison registries [-h]
                            [--name {attention,ffn,activation,position,optimizer,scheduler,tokenizer,sampler,normalization,quantization,block,head,loss,embedding}]

options:
  -h, --help            show this help message and exit
  --name {attention,ffn,activation,position,optimizer,scheduler,tokenizer,sampler,normalization,quantization,block,head,loss,embedding}
```

## serve

```text
usage: deskbison serve [-h] --checkpoint CHECKPOINT [--host HOST]
                       [--port PORT] [--device DEVICE]
                       [--api-key-env API_KEY_ENV] [--workspace WORKSPACE]
                       [--max-request-bytes MAX_REQUEST_BYTES]
                       [--max-concurrency MAX_CONCURRENCY]
                       [--request-timeout REQUEST_TIMEOUT]
                       [--allowed-origin ALLOWED_ORIGIN]

options:
  -h, --help            show this help message and exit
  --checkpoint CHECKPOINT
  --host HOST
  --port PORT
  --device DEVICE
  --api-key-env API_KEY_ENV
                        Environment variable containing the server API key.
  --workspace WORKSPACE
                        Root for server file access.
  --max-request-bytes MAX_REQUEST_BYTES
  --max-concurrency MAX_CONCURRENCY
  --request-timeout REQUEST_TIMEOUT
  --allowed-origin ALLOWED_ORIGIN
                        Allowed browser origin; repeatable.
```

## tokenizer-report

```text
usage: deskbison tokenizer-report [-h] --input INPUT [INPUT ...]
                                  [--tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}]
                                  [--tokenizer-path TOKENIZER_PATH]
                                  [--text-key TEXT_KEY] [--limit LIMIT]
                                  [--out OUT]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --tokenizer {byte,byte-native,bpe,python-bpe,native-bpe,wordpiece,sentencepiece}
  --tokenizer-path TOKENIZER_PATH
  --text-key TEXT_KEY
  --limit LIMIT
  --out OUT
```

## tokenizer-status

```text
usage: deskbison tokenizer-status [-h]

options:
  -h, --help  show this help message and exit
```

## train

```text
usage: deskbison train [-h] --config CONFIG [--no-tui]

options:
  -h, --help       show this help message and exit
  --config CONFIG
  --no-tui         Disable the live terminal UI even on an interactive TTY.
```

## train-tokenizer

```text
usage: deskbison train-tokenizer [-h] --input INPUT [INPUT ...] --out OUT
                                 [--type {bpe,native-bpe,python-bpe,wordpiece,sentencepiece,unigram}]
                                 [--vocab-size VOCAB_SIZE]
                                 [--min-frequency MIN_FREQUENCY]
                                 [--text-key TEXT_KEY]
                                 [--text-column TEXT_COLUMN]
                                 [--max-records MAX_RECORDS] [--dry-run]
                                 [--no-progress]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --out OUT
  --type {bpe,native-bpe,python-bpe,wordpiece,sentencepiece,unigram}
  --vocab-size VOCAB_SIZE
  --min-frequency MIN_FREQUENCY
  --text-key TEXT_KEY
  --text-column TEXT_COLUMN
                        Structured text column to train on. Can be repeated.
  --max-records MAX_RECORDS
  --dry-run             Scan and report training corpus health without
                        fitting.
  --no-progress         Disable the merge progress bar.
```

## tui

```text
usage: deskbison tui [-h] [--run RUN] [--project PROJECT]

options:
  -h, --help         show this help message and exit
  --run RUN          Run directory to monitor.
  --project PROJECT  Project manifest for the bounded harness console.
```

## validate-config

```text
usage: deskbison validate-config [-h] --config CONFIG [--allow-unknown]

options:
  -h, --help       show this help message and exit
  --config CONFIG
  --allow-unknown  Compatibility mode: warn about unknown keys instead of
                   rejecting them.
```

## validate-dataset

```text
usage: deskbison validate-dataset [-h] --input INPUT [INPUT ...]
                                  [--text-key TEXT_KEY] [--limit LIMIT]

options:
  -h, --help            show this help message and exit
  --input INPUT [INPUT ...]
  --text-key TEXT_KEY
  --limit LIMIT
```

## web

```text
usage: deskbison web [-h] [--run RUN] [--host HOST] [--port PORT]
                     [--no-browser] [--api-key-env API_KEY_ENV]
                     [--workspace WORKSPACE]
                     [--max-request-bytes MAX_REQUEST_BYTES]
                     [--max-concurrency MAX_CONCURRENCY]
                     [--request-timeout REQUEST_TIMEOUT]
                     [--allowed-origin ALLOWED_ORIGIN]

options:
  -h, --help            show this help message and exit
  --run RUN             Run directory to monitor.
  --host HOST
  --port PORT
  --no-browser          Do not auto-open a browser.
  --api-key-env API_KEY_ENV
                        Environment variable containing the server API key.
  --workspace WORKSPACE
                        Root for server file access.
  --max-request-bytes MAX_REQUEST_BYTES
  --max-concurrency MAX_CONCURRENCY
  --request-timeout REQUEST_TIMEOUT
  --allowed-origin ALLOWED_ORIGIN
                        Allowed browser origin; repeatable.
```

## Service and effect boundaries

Keep services on localhost. Review authentication, request limits and isolation before sharing a server.
A model selection grants no tool capabilities. Writes and test runs require permission and approval.
See [repository tools](coding-agent-architecture.md) for the limits of process isolation.
