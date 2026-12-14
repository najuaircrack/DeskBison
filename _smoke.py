"""Import smoke check retained for maintainers; use pytest for behavior checks."""

import importlib

MODULES = [
    "deskbison.cli",
    "deskbison.config",
    "deskbison.server",
    "deskbison.webapp",
    "deskbison.model.transformer",
    "deskbison.data.dataset",
    "deskbison.data.formats",
    "deskbison.data.profiler",
    "deskbison.data.tokenizer",
    "deskbison.training.trainer",
    "deskbison.training.pipeline",
    "deskbison.training.checkpoint",
    "deskbison.generation.engine",
    "deskbison.generation.sampling",
    "deskbison.evaluation.metrics",
    "deskbison.export.onnx",
    "deskbison.export.gguf",
]


def main() -> int:
    failures: list[str] = []
    for name in MODULES:
        try:
            importlib.import_module(name)
        except Exception as exc:  # pragma: no cover - diagnostic script
            failures.append(f"{name}: {type(exc).__name__}: {exc}")
    print(f"OK {len(MODULES) - len(failures)}/{len(MODULES)}")
    for failure in failures:
        print(f"FAIL {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
