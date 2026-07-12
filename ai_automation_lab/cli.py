from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .models import to_plain_data
from .workflows.email_summary import summarize_email
from .workflows.task_extract import extract_tasks
from .workflows.ticket_triage import triage_tickets


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "ticket-triage":
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        result = triage_tickets(data)
    elif args.command == "email-summary":
        content = Path(args.input).read_text(encoding="utf-8")
        result = summarize_email(content)
    elif args.command == "task-extract":
        content = Path(args.input).read_text(encoding="utf-8")
        result = extract_tasks(content)
    else:
        parser.error("A command is required.")

    print(format_result(result, args.format))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run AI-style automation workflows.")
    subparsers = parser.add_subparsers(dest="command")

    add_common_options(
        subparsers.add_parser("ticket-triage", help="Prioritize and categorize support tickets.")
    )
    add_common_options(
        subparsers.add_parser("email-summary", help="Summarize an email and extract action items.")
    )
    add_common_options(
        subparsers.add_parser("task-extract", help="Extract owners, tasks, and due dates from notes.")
    )

    return parser


def add_common_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--input", required=True, help="Path to input file.")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format.")


def format_result(result: Any, output_format: str) -> str:
    plain = to_plain_data(result)

    if output_format == "json":
        return json.dumps(plain, indent=2)

    if isinstance(plain, list):
        return "\n\n".join(format_markdown_item(item) for item in plain)

    return format_markdown_item(plain)


def format_markdown_item(item: Any) -> str:
    if isinstance(item, dict):
        lines = []
        for key, value in item.items():
            label = key.replace("_", " ").title()
            if isinstance(value, list):
                lines.append(f"**{label}:**")
                lines.extend(f"- {entry}" for entry in value)
            else:
                lines.append(f"**{label}:** {value}")
        return "\n".join(lines)

    return str(item)

