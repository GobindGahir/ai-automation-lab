from __future__ import annotations

from typing import Any

from ai_automation_lab.models import TicketFinding


CATEGORY_KEYWORDS = {
    "Identity": ["password", "locked", "mfa", "account", "login", "sign-in", "signin"],
    "Messaging": ["mailbox", "email", "outlook", "smtp", "calendar"],
    "Endpoint": ["laptop", "device", "intune", "windows", "patch"],
    "Network": ["vpn", "dns", "wifi", "firewall", "network"],
}

HIGH_KEYWORDS = ["outage", "blocked", "deadline", "payroll", "executive", "security", "breach"]
MEDIUM_KEYWORDS = ["failed", "unable", "error", "locked", "expired"]


def triage_tickets(tickets: list[dict[str, Any]]) -> list[TicketFinding]:
    findings = []
    for ticket in tickets:
        ticket_id = str(ticket.get("id", "UNKNOWN"))
        title = str(ticket.get("title", "")).strip()
        description = str(ticket.get("description", "")).strip()
        content = f"{title} {description}".lower()

        category = detect_category(content)
        priority = detect_priority(content)
        recommendation = build_recommendation(category, priority)

        findings.append(
            TicketFinding(
                ticket_id=ticket_id,
                title=title or "Untitled ticket",
                category=category,
                priority=priority,
                recommendation=recommendation,
            )
        )

    return findings


def detect_category(content: str) -> str:
    scores = {
        category: sum(1 for keyword in keywords if keyword in content)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    best_category = max(scores, key=scores.get)
    return best_category if scores[best_category] > 0 else "General IT"


def detect_priority(content: str) -> str:
    if any(keyword in content for keyword in HIGH_KEYWORDS):
        return "High"

    if any(keyword in content for keyword in MEDIUM_KEYWORDS):
        return "Medium"

    return "Low"


def build_recommendation(category: str, priority: str) -> str:
    if priority == "High":
        return f"Escalate to the {category} queue and review within the next service window."

    if priority == "Medium":
        return f"Route to the {category} queue and validate user impact."

    return f"Assign to the {category} queue for standard handling."

