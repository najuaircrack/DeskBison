"""Generate the configuration tables from runtime dataclass definitions."""
from __future__ import annotations

import argparse
import dataclasses
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from deskbison.config import (  # noqa: E402
    DataConfig,
    InferenceConfig,
    ModelConfig,
    MoEConfig,
    TrainConfig,
)


def render() -> str:
    tick = chr(96)
    lines = [
        "# DeskBison configuration reference", "",
        "Start from [c-tiny.yaml](../configs/c-tiny.yaml) and run",
        "`deskbison validate-config --config configs/c-tiny.yaml` after editing.",
        "Use the [agent guide](agent-platform-architecture.md) for project manifests.", "",
        "These tables show defaults before derived values and presets are applied.",
        "When unset, `n_kv_heads` follows `n_heads` and `ffn_type` follows the MoE or activation setting.",
        "The validation command rejects unknown keys by default. Example paths are relative to the repository root.", "",
        "Generated from the runtime dataclasses by `python scripts/generate_config_docs.py`. Verify with `--check`.", "",
    ]
    for section, cls in (("model", ModelConfig), ("training", TrainConfig),
                         ("data", DataConfig), ("inference", InferenceConfig), ("model.moe", MoEConfig)):
        lines += [f"## {tick}{section}{tick} — {tick}{cls.__name__}{tick}", "",
                  "| Field | Type | Declared default |", "| --- | --- | --- |"]
        for item in dataclasses.fields(cls):
            default = item.default
            if default is dataclasses.MISSING:
                default = item.default_factory() if item.default_factory is not dataclasses.MISSING else "required"
            text = repr(default).replace("|", r"\|").replace(tick, "\\" + tick)
            type_name = str(item.type).replace("|", r"\|")
            lines.append(f"| {tick}{item.name}{tick} | {tick}{type_name}{tick} | {tick}{text}{tick} |")
        lines.append("")
    lines += [
        "## Behavior and implementation limits", "",
        "- Effective batch is derived from micro batch, gradient accumulation and distributed world size.",
        "- Use byte tokenization for smoke tests. Check token coverage and special IDs for language and code tasks.",
        "- Chat/instruction packing labels assistant or completion targets and records its masking/split policy.",
        "- A nonzero validation fraction requires distinct source groups. The packer keeps groups separate.",
        "- CPU precision, thread and resource controls must be evaluated on the target machine.",
        "- Paged, chunked, local-block sparse and periodic-global attention have portable reference implementations. Measure performance on the intended device.",
        "- External FlashAttention availability and compatibility determine the selected kernel.",
        "- Mamba/RWKV entries are experimental mixers. The Sophia-inspired optimizer uses an approximate estimator.",
        "- Int4, GPTQ and AWQ require an implemented external backend. Inspect the selected implementation.",
        "- See [training.md](training.md), [architecture.md](architecture.md) and [roadmap.md](roadmap.md) for public workflows and outstanding gates.", "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = ROOT / "docs" / "configuration.md"
    text = render()
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            raise SystemExit("Configuration reference is stale; run scripts/generate_config_docs.py")
        print("Configuration reference matches runtime schemas")
    else:
        target.write_text(text, encoding="utf-8")
        print("Generated docs/configuration.md")


if __name__ == "__main__":
    main()

