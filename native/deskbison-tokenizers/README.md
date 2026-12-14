# DeskBison tokenizers for Rust and Python

`deskbison-tokenizers` is the optional PyO3 extension. It supplies batch byte tokenization, byte-level BPE training and encoding, text cleaning helpers and a read-only memory-mapped corpus reader. The Python package works without a Rust installation.

## Build in a virtual environment

Start at the repository root with an [active Python environment](../../README.md#quickstart), a stable Rust toolchain and the platform's native build tools.

```sh
python -m pip install -e ".[dev,tokenizers,native]"
cargo fetch --locked --manifest-path native/deskbison-tokenizers/Cargo.toml
maturin develop --release --locked --manifest-path native/deskbison-tokenizers/Cargo.toml
deskbison tokenizer-status
```

The `native` extra installs Maturin. The build installs `deskbison_tokenizers` into the active environment. Check for `"available": true` and a `rust:` backend. Use `python -c "import deskbison_tokenizers as t; print(t.__version__)"` to verify the new module directly. DeskBison also discovers earlier compatible extensions during migration.

## Select an implementation

| Python or CLI option | Behavior |
| --- | --- |
| `byte` | Python byte tokenizer with four reserved IDs and 256 byte values. Useful for a smoke test. |
| `byte-native` | Uses the extension when present and preserves the Python byte ID layout. |
| `native-bpe` | Trains or reads the built-in BPE format. A Python fallback is available. |
| `python-bpe` | Runs the built-in Python BPE implementation explicitly. |

To require an extension in Python, construct `NativeByteTokenizer(require_native=True)` from [native_tokenizer.py](../../src/deskbison/data/native_tokenizer.py). For [memory-mapped input](../../src/deskbison/data/mmap_reader.py), `MmapCorpusReader` exposes the selected backend and counters for records, bytes, skipped records and invalid UTF-8. Keep the file immutable while the reader is open. Use buffered reading for changing files. BPE fitting still needs memory for vocabulary and pair statistics.

## Verify the build

After the initial Cargo fetch, these tests can run offline. The Rust tests embed Python, so they need an interpreter with development libraries. Maturin enables `pyo3/extension-module` in [pyproject.toml](pyproject.toml) when it builds a Python extension. Enabling that feature for all builds in [Cargo.toml](Cargo.toml) prevents the Linux test executable from linking to Python.

```sh
cargo test --locked --offline --manifest-path native/deskbison-tokenizers/Cargo.toml
python -m pytest -q tests/test_native_tokenizer.py tests/test_data_modernization.py
```

On Windows, the test executable needs the base interpreter's Python DLL on `PATH`. The [combined check](../../CONTRIBUTING.md#verification) sets that path for the Rust test step.

After creating the [public C examples](../../docs/c-tiny.md), compare both backends on identical files.

```sh
deskbison benchmark-tokenizer --input data/demo/public-c-tiny --tokenizer byte
deskbison benchmark-tokenizer --input data/demo/public-c-tiny --tokenizer byte-native
```

Check backend selection before interpreting timings. Larger corpora, batch sizes and thread counts can change the result. Native WordPiece, Unigram, SIMD normalization and Arrow extraction remain [open work](../../docs/roadmap.md).
