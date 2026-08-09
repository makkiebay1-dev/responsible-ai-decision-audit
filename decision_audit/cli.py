"""Command-line interface for decision audits."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .audit import AuditValidationError, audit_decision, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-decision-audit",
        description="Audit the governance readiness of an AI-assisted business decision.",
    )
    parser.add_argument("input", type=Path, help="Path to a UTF-8 JSON decision record")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Report format (default: markdown)",
    )
    parser.add_argument("--output", type=Path, help="Write the report to this file")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        with args.input.open(encoding="utf-8") as handle:
            record = json.load(handle)
        report = audit_decision(record)
    except (OSError, json.JSONDecodeError, AuditValidationError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    output = json.dumps(report, indent=2) + "\n" if args.format == "json" else render_markdown(report)
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
