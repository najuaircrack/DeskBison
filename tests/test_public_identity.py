"""Exercise the public DeskBison identity and existing local project formats."""
from __future__ import annotations

import importlib
import json
from pathlib import Path

import pytest

from deskbison import DeskBisonConfig
from deskbison.agent.project import load_project_manifest
from deskbison.agent.repository import RepositoryWorkspace
from deskbison.cli import _serving_options, build_parser
from deskbison.config import parse_config
from deskbison.data.tokenizer import PurePythonBPETokenizer, load_tokenizer
from deskbison.imports import load_registry, registry_path


def test_public_cli_identity_and_explicit_run_path():
    parser = build_parser()
    assert parser.prog == "deskbison"
    assert parser.parse_args(["web"]).run == "runs/deskbison"
    args = parser.parse_args(["tui", "--run", "runs/example"])
    assert args.cmd == "tui"
    assert args.run == "runs/example"


def test_legacy_imports_share_types_and_registry():
    from nanoforge.model import NanoforgeModel

    from deskbison.model import DeskBisonModel
    from nanoforge import NanoforgeConfig

    assert NanoforgeConfig is DeskBisonConfig
    assert NanoforgeModel is DeskBisonModel
    for path in ("config", "registry", "agent.protocol", "model.transformer", "data.tokenizer"):
        old = importlib.import_module(f"nanoforge.{path}")
        new = importlib.import_module(f"deskbison.{path}")
        assert old is new
        assert new.__spec__.name == f"deskbison.{path}"
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("nanoforge.nonexistent")


def test_environment_precedence(monkeypatch, tmp_path):
    monkeypatch.delenv("DESKBISON_API_KEY", raising=False)
    monkeypatch.delenv("DESKBISON_MODEL_REGISTRY", raising=False)
    monkeypatch.setenv("LATTICEKIN_API_KEY", "synthetic-legacy-value")
    monkeypatch.setenv("NANOFORGE_MODEL_REGISTRY", str(tmp_path / "old"))
    cli = build_parser()
    assert _serving_options(cli.parse_args(["web"]))["api_key"] == "synthetic-legacy-value"
    assert registry_path() == tmp_path / "old"
    monkeypatch.setenv("DESKBISON_API_KEY", "synthetic-current-value")
    monkeypatch.setenv("DESKBISON_MODEL_REGISTRY", str(tmp_path / "new"))
    assert _serving_options(cli.parse_args(["web"]))["api_key"] == "synthetic-current-value"
    assert registry_path() == tmp_path / "new"
    monkeypatch.delenv("UNSET_TEST_KEY", raising=False)
    args = cli.parse_args(["web", "--api-key-env", "UNSET_TEST_KEY"])
    assert _serving_options(args)["api_key"] is None


def test_legacy_registry_and_numeric_checkpoint_config(tmp_path):
    registry = tmp_path / "imports.json"
    registry.write_text(json.dumps({"archive": {"name": "archive", "source": "old.gguf",
                        "backend": "nanoforge_gguf", "format": "gguf"}}), encoding="utf-8")
    assert load_registry(registry)["archive"].backend == "deskbison_gguf"
    cfg = parse_config('{"model": {"norm_eps": 1e-05}, "training": {"eps": 1e-08}}', strict=True)
    assert cfg.model.norm_eps == 1e-5 and cfg.training.eps == 1e-8
    with pytest.raises(TypeError):
        parse_config('model: {norm_eps: "1e-05"}', strict=True)


def test_legacy_tokenizer_roundtrip(tmp_path):
    path = tmp_path / "tokenizer.json"
    original = PurePythonBPETokenizer()
    original.save(path)
    saved = json.loads(path.read_text(encoding="utf-8"))
    assert saved["type"] == "deskbison_python_bpe"
    saved["type"] = "nanoforge_python_bpe"
    path.write_text(json.dumps(saved), encoding="utf-8")
    sample = "<|fim_prefix|>local"
    for kind in ("bpe", "python-bpe", "native-bpe"):
        assert load_tokenizer(kind, path).encode(sample) == original.encode(sample)


def test_default_and_explicit_trace_locations(tmp_path):
    path = tmp_path / "project.yaml"
    path.write_text("name: demo\n", encoding="utf-8")
    assert load_project_manifest(path).trace_dir == ".deskbison/traces"
    path.write_text("name: demo\ntrace_dir: .latticekin/traces\n", encoding="utf-8")
    assert load_project_manifest(path).trace_dir == ".latticekin/traces"
    workspace = RepositoryWorkspace(tmp_path)
    for dirname in (".deskbison", ".latticekin"):
        file = Path(dirname) / "private.json"
        (tmp_path / dirname).mkdir()
        (tmp_path / file).write_text("{}", encoding="utf-8")
        with pytest.raises(PermissionError):
            workspace.read_file(file.as_posix())


def test_studio_serves_the_packaged_mark(tmp_path):
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from deskbison.webapp import create_app

    with TestClient(create_app(workspace_root=tmp_path)) as client:
        home = client.get("/")
        assert "<title>DeskBison Studio</title>" in home.text
        assert 'href="/favicon.svg"' in home.text
        for path in ("/favicon.svg", "/favicon.ico"):
            icon = client.get(path)
            assert icon.status_code == 200
            assert icon.headers["content-type"].startswith("image/svg+xml")
            assert "<svg" in icon.text and "DeskBison" in icon.text


def test_read_only_example_completes_and_replays(tmp_path, capsys):
    from shutil import copyfile

    from deskbison.cli import main

    configs = Path(__file__).resolve().parents[1] / "configs"
    project = tmp_path / "project-example.yaml"
    copyfile(configs / project.name, project)
    manifest = load_project_manifest(project)
    assert manifest.capabilities == {"workspace.read"}
    assert set(manifest.enabled_tools) == {"repo.list_files", "repo.read_file", "repo.search"}
    main(["agent-run", "--project", str(project), "--request", "List up to eight YAML files",
          "--actions", str(configs / "agent-actions.json")])
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "completed"
    assert result["observations"][0]["output"]["files"] == [project.name]
    main(["agent-replay", "--trace", str(tmp_path / result["trace_path"])])
    replay = json.loads(capsys.readouterr().out)
    assert replay["trace_complete"] and not replay["side_effects_applied"]
