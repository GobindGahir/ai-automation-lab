# AI Automation Lab

A practical Python lab for building small AI-assisted business automations.

The first version runs fully offline using deterministic local logic, so it is safe to demo without API keys or paid services. The project is structured so an OpenAI, Azure OpenAI, or internal model provider can be added later behind the same workflow interface.

## What Is Included

- Ticket triage automation
- Email summary automation
- Task extraction automation
- CLI runner
- Sample input files
- JSON and Markdown output options
- Unit tests
- Provider interface for future AI integration

## Use Cases

This lab is useful for learning how AI-style automation workflows are structured before connecting real enterprise systems such as:

- ServiceNow
- Jira
- Microsoft Graph
- Outlook
- Teams
- SharePoint
- Power Automate

## Requirements

- Python 3.10+

No third-party packages are required for the MVP.

## Quick Start

Run ticket triage:

```powershell
python -m ai_automation_lab ticket-triage --input samples/tickets.json --format markdown
```

Run email summary:

```powershell
python -m ai_automation_lab email-summary --input samples/email.txt
```

Run task extraction:

```powershell
python -m ai_automation_lab task-extract --input samples/meeting-notes.txt --format json
```

## Example Ticket Triage Output

```text
INC1001 | High | Identity | User locked out before payroll deadline.
Recommendation: Escalate to identity/helpdesk queue and review account status.
```

## Project Structure

```text
ai-automation-lab/
  ai_automation_lab/
    __main__.py
    cli.py
    models.py
    workflows/
  samples/
  tests/
  docs/
```

## Roadmap

- OpenAI provider implementation
- Azure OpenAI provider implementation
- Microsoft Graph email ingestion
- ServiceNow/Jira ticket export
- HTML report output
- GitHub Actions test workflow

## Disclaimer

This project is a learning and portfolio lab. Review all automation decisions before using them in production workflows.

