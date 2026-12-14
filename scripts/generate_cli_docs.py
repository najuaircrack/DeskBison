"""Generate CLI reference from the actual argparse public interface."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from deskbison.cli import build_parser  # noqa: E402


def render() -> str:
    parser = build_parser()
    fence = chr(96) * 3
    lines = [
        "# DeskBison CLI reference", "",
        "Run `deskbison COMMAND --help` to see the options for one command.",
        "The same commands work with `python -m deskbison`. Start with the [quickstart](../README.md#quickstart),",
        "[training guide](training.md) or [agent walkthrough](agent-platform-architecture.md).", "",
        "Generated from the argument parser by `python scripts/generate_cli_docs.py`. Verify with `--check`.", "",
        "## Main command", "", fence + "text", parser.format_help().rstrip(), fence, "",
    ]
    actions = [action for action in parser._actions if isinstance(action, argparse._SubParsersAction)]
    for action in actions:
        for name, child in sorted(action.choices.items()):
            lines += [f"## {name}", "", fence + "text", child.format_help().rstrip(), fence, ""]
    lines += [
        "## Service and effect boundaries", "",
        "Keep services on localhost. Review authentication, request limits and isolation before sharing a server.",
        "A model selection grants no tool capabilities. Writes and test runs require permission and approval.",
        "See [repository tools](coding-agent-architecture.md) for the limits of process isolation.", "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = ROOT / "docs" / "cli.md"
    text = render()
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            raise SystemExit("CLI reference is stale; run scripts/generate_cli_docs.py")
        print("CLI reference matches public parser")
    else:
        target.write_text(text, encoding="utf-8")
        print("Generated docs/cli.md")


if __name__ == "__main__":
    main()

