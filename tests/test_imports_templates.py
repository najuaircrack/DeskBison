from __future__ import annotations

from deskbison.imports import detect_model_format, import_model, load_registry
from deskbison.templates import build_template_config


def test_import_registry_records_gguf(tmp_path, monkeypatch):
    registry = tmp_path / "imports.json"
    model = tmp_path / "tiny.gguf"
    model.write_bytes(b"GGUF")
    monkeypatch.setenv("DESKBISON_MODEL_REGISTRY", str(registry))
    entry = import_model(str(model), "tiny")
    assert entry.backend == "llama_cpp"
    assert load_registry()["tiny"].source == str(model)


def test_detect_huggingface_source():
    assert detect_model_format("mistralai/Mistral-7B-v0.1") == ("huggingface", "transformers")


def test_template_config_contains_cpu_chat_defaults():
    cfg = build_template_config("chat assistant", "8GB", "fast/small", "parquet chat")
    assert "d_model: 256" in cfg
    assert "mode: chat" in cfg
    assert "--text-column messages" in cfg


def test_auto_train_prepare_only_writes_config_and_packed_data(tmp_path, monkeypatch):
    import json

    from deskbison.cli import main

    data = tmp_path / "raw"
    data.mkdir()
    (data / "chat.jsonl").write_text(
        "\n".join(json.dumps({"messages": [{"role": "user", "content": prompt},
                                            {"role": "assistant", "content": reply}]})
                  for prompt, reply in [("Hi", "Hello"), ("Bye", "Goodbye")]) + "\n",
        encoding="utf-8",
    )
    config = tmp_path / "configs" / "chat.yaml"
    packed = tmp_path / "packed"
    main(
        [
            "auto-train",
            "--input",
            str(data),
            "--name",
            "chat",
            "--mode",
            "chat",
            "--tokenizer",
            "byte",
            "--seq-len",
            "32",
            "--packed-dir",
            str(packed),
            "--config-out",
            str(config),
            "--no-train",
        ]
    )
    assert config.exists()
    assert (packed / "train.bin").exists()
    assert (packed / "train.labels.bin").exists()


def test_auto_train_config_uses_the_fitted_vocabulary(tmp_path, monkeypatch):
    import json

    from deskbison.cli import main
    from deskbison.config import load_config
    from deskbison.data.tokenizer import load_tokenizer

    monkeypatch.chdir(tmp_path)
    source = tmp_path / "raw"
    source.mkdir()
    for index in range(4):
        (source / f"{index}.txt").write_text(
            f"The red ferry is ready at pier {index}. " * 10, encoding="utf-8"
        )
    main(["auto-train", "--input", "raw", "--name", "small", "--mode", "generative",
          "--tokenizer", "python-bpe", "--vocab-size", "8000", "--seq-len", "32",
          "--max-steps", "2", "--no-train"])
    cfg = load_config("configs/small.yaml")
    tokenizer = load_tokenizer(cfg.data.tokenizer_type, cfg.data.tokenizer_path)
    manifest = json.loads((tmp_path / "data/packed/small/packing.manifest.json").read_text())
    assert tokenizer.vocab_size < 8000
    assert cfg.model.vocab_size == manifest["tokenizer"]["vocab_size"] == tokenizer.vocab_size
