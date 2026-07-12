from __future__ import annotations

from typing import Protocol


class TextAutomationProvider(Protocol):
    def complete(self, instruction: str, content: str) -> str:
        """Return generated text for an instruction and content block."""


class LocalRulesProvider:
    """Deterministic local provider used for demos, tests, and offline development."""

    def complete(self, instruction: str, content: str) -> str:
        return f"{instruction.strip()}\n\n{content.strip()}"

