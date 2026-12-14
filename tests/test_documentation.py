"""Verify the distributed DeskBison guides against their local files and public APIs."""
from __future__ import annotations

import json
import re
import shlex
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

from deskbison.cli import build_parser

ROOT = Path(__file__).resolve().parents[1]
GUIDES = [
    ROOT / name for name in (
        "README.md", "AGENTS.md", "CONTRIBUTING.md", "GATES.md", "CHANGELOG.md",
        "web/README.md", "native/deskbison-tokenizers/README.md",
    )
] + sorted((ROOT / "docs").glob("*.md"))


def _headings(markdown: str) -> set[str]:
    headings = re.findall(r"^#{1,6}\s+(.+)$", markdown, re.MULTILINE)
    return {re.sub(r"[^\w -]", "", text.lower()).replace(" ", "-") for text in headings}


def test_local_guide_links_and_heading_targets():
    for guide in GUIDES:
        prose = re.sub(r"```.*?```", "", guide.read_text(encoding="utf-8"), flags=re.DOTALL)
        links = re.findall(r"\]\(([^)\s]+)\)", prose)
        links.extend(re.findall(r'(?:href|src|srcset)="([^"]+)"', prose))
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (guide.parent / unquote(url.path)).resolve() if url.path else guide
            assert target.is_relative_to(ROOT) and target.exists(), (guide, link)
            if url.fragment and target.suffix == ".md":
                assert unquote(url.fragment) in _headings(target.read_text(encoding="utf-8")), (guide, link)


def test_checkout_and_migration_use_the_current_github_repository():
    repository = "https://github.com/najuaircrack/DeskBison"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    migration = (ROOT / "docs/migration.md").read_text(encoding="utf-8")
    assert f"git clone {repository}.git" in readme
    assert f"git remote set-url origin {repository}.git" in migration
    assert "git remote set-url origin git@github.com:najuaircrack/DeskBison.git" in migration
    for guide in GUIDES:
        assert "github.com/najuaircrack/nanoforge" not in guide.read_text(encoding="utf-8").lower(), guide


def test_guide_commands_match_the_public_parser():
    parser = build_parser()
    commands = set()
    for guide in GUIDES:
        markdown = guide.read_text(encoding="utf-8")
        for block in re.findall(r"```(?:sh|powershell)\n(.*?)```", markdown, re.DOTALL):
            for line in block.splitlines():
                if line.startswith("deskbison "):
                    args = parser.parse_args(shlex.split(line)[1:])
                    commands.add(args.cmd)
    assert {"train", "agent-run", "agent-replay", "export", "serve"}.issubset(commands)


def test_manual_actions_match_the_guide():
    guide = (ROOT / "docs/agent-platform-architecture.md").read_text(encoding="utf-8")
    example = re.search(r"```json\n(.*?)```", guide, re.DOTALL)
    assert example is not None
    assert json.loads(example.group(1)) == json.loads(
        (ROOT / "configs/agent-actions.json").read_text(encoding="utf-8")
    )


def test_readme_and_studio_share_the_bison_mark():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert 'src="docs/assets/deskbison.svg" alt="DeskBison"' in readme
    assert 'media="(prefers-color-scheme: dark)" srcset="docs/assets/deskbison-dark.svg"' in readme
    silhouettes = set()
    for name in ("docs/assets/deskbison.svg", "docs/assets/deskbison-dark.svg",
                 "docs/assets/deskbison-mark.svg", "web/public/favicon.svg"):
        svg = ET.parse(ROOT / name).getroot()
        assert svg.findtext("{*}title") == "DeskBison"
        silhouettes.add(svg.find(".//{*}path").attrib["d"])
    assert len(silhouettes) == 1
    assert (ROOT / "web/public/favicon.svg").read_bytes() == (
        ROOT / "src/deskbison/web_dist/favicon.svg"
    ).read_bytes()
