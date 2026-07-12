# Provider Design

The MVP uses deterministic local logic so demos and tests can run without external services.

Future provider implementations should follow the `TextAutomationProvider` protocol:

```python
class TextAutomationProvider(Protocol):
    def complete(self, instruction: str, content: str) -> str:
        ...
```

## Suggested Providers

- Local rules provider for tests and offline demos
- OpenAI provider for hosted model calls
- Azure OpenAI provider for enterprise tenants
- Internal API provider for organization-hosted models

## Security Guidance

- Do not commit API keys.
- Load secrets from environment variables or a vault.
- Log request IDs, not raw sensitive content.
- Add redaction for PII and credentials before model calls.
- Keep humans in the approval loop for identity, access, and production-change workflows.

