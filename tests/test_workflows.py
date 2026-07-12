import unittest

from ai_automation_lab.workflows.email_summary import summarize_email
from ai_automation_lab.workflows.task_extract import extract_tasks
from ai_automation_lab.workflows.ticket_triage import triage_tickets


class WorkflowTests(unittest.TestCase):
    def test_ticket_triage_detects_identity_high_priority(self):
        findings = triage_tickets(
            [
                {
                    "id": "INC1",
                    "title": "Password locked before payroll deadline",
                    "description": "User is blocked from sign-in.",
                }
            ]
        )

        self.assertEqual(findings[0].category, "Identity")
        self.assertEqual(findings[0].priority, "High")

    def test_email_summary_extracts_actions(self):
        summary = summarize_email(
            "Subject: Test\n\nCompleted migration pilot. Please review failed mailbox items."
        )

        self.assertEqual(summary.subject, "Test")
        self.assertEqual(summary.action_items, ["Please review failed mailbox items."])

    def test_task_extract_detects_owner_task_and_due_date(self):
        tasks = extract_tasks("Alice will review the report by Friday.")

        self.assertEqual(tasks[0].owner, "Alice")
        self.assertEqual(tasks[0].task, "review the report")
        self.assertEqual(tasks[0].due, "Friday")


if __name__ == "__main__":
    unittest.main()

