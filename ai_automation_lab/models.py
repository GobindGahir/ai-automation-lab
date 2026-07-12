from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class TicketFinding:
    ticket_id: str
    title: str
    category: str
    priority: str
    recommendation: str


@dataclass(frozen=True)
class EmailSummary:
    subject: str
    summary: str
    sentiment: str
    action_items: list[str]


@dataclass(frozen=True)
class TaskItem:
    owner: str
    task: str
    due: str
    source: str


def to_plain_data(value: Any) -> Any:
    if isinstance(value, list):
        return [to_plain_data(item) for item in value]

    if hasattr(value, "__dataclass_fields__"):
        return asdict(value)

    return value

