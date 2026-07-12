from __future__ import annotations

import re

from ai_automation_lab.models import TaskItem


TASK_PATTERN = re.compile(
    r"(?P<owner>[A-Z][a-zA-Z]+)\s+(?:to|will|should)\s+(?P<task>.+?)(?:\s+by\s+(?P<due>[^.]+))?\.",
    re.IGNORECASE,
)


def extract_tasks(content: str) -> list[TaskItem]:
    tasks = []

    for match in TASK_PATTERN.finditer(content):
        owner = match.group("owner").strip().title()
        task = match.group("task").strip()
        due = (match.group("due") or "Not specified").strip()
        source = match.group(0).strip()
        tasks.append(TaskItem(owner=owner, task=task, due=due, source=source))

    return tasks

