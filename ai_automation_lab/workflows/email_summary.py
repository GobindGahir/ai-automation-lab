from __future__ import annotations

import re

from ai_automation_lab.models import EmailSummary


NEGATIVE_WORDS = ["blocked", "failed", "urgent", "issue", "risk", "delayed", "unable"]
POSITIVE_WORDS = ["completed", "resolved", "approved", "ready", "successful"]


def summarize_email(content: str) -> EmailSummary:
    subject = extract_subject(content)
    body = remove_subject_line(content)
    sentences = split_sentences(body)
    summary = " ".join(sentences[:2]) if sentences else body[:180].strip()
    sentiment = detect_sentiment(body)
    action_items = extract_action_items(body)

    return EmailSummary(
        subject=subject,
        summary=summary or "No summary available.",
        sentiment=sentiment,
        action_items=action_items,
    )


def extract_subject(content: str) -> str:
    for line in content.splitlines():
        if line.lower().startswith("subject:"):
            return line.split(":", 1)[1].strip()

    return "No subject"


def remove_subject_line(content: str) -> str:
    lines = [line for line in content.splitlines() if not line.lower().startswith("subject:")]
    return "\n".join(lines).strip()


def split_sentences(content: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", content) if part.strip()]


def detect_sentiment(content: str) -> str:
    lowered = content.lower()
    negative = sum(1 for word in NEGATIVE_WORDS if word in lowered)
    positive = sum(1 for word in POSITIVE_WORDS if word in lowered)

    if negative > positive:
        return "Needs Attention"

    if positive > negative:
        return "Positive"

    return "Neutral"


def extract_action_items(content: str) -> list[str]:
    items = []
    for line in split_sentences(content):
        stripped = line.strip(" -\t")
        lowered = stripped.lower()
        if lowered.startswith(("please ", "can you ", "action:", "todo:", "follow up")):
            items.append(stripped)

    return items or ["No explicit action items found."]
