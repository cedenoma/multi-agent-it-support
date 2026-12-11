
import unittest
import json
from unittest.mock import patch

import agents
from app import app, validate_history


class TestConversation(unittest.TestCase):

    def test_conversation_context(self):
        history = [
            {
                "role": "user",
                "content": "My Windows 11 laptop cannot connect to Wi-Fi."
            },
            {
                "role": "assistant",
                "content": "Have you restarted your router?"
            }
        ]

        context = agents.build_context(
            "Yes, but it still does not work.",
            history
        )

        data = json.loads(context)

        self.assertEqual(
            data["conversation_history"], history
        )

        self.assertEqual(
            data["current_user_message"],
            "Yes, but it still does not work."
        )

    def test_history_limit(self):
        history = [
            {"role": "user", "content": f"Message {i}"}
            for i in range(15)
        ]

        result = validate_history(history)

        self.assertEqual(len(result), 10)
        self.assertEqual(
            result[0]["content"], "Message 5"
        )

    def test_invalid_history(self):
        history = [
            {"role": "system", "content": "Invalid role"},
            {"role": "user", "content": 123},
            {"role": "assistant", "content": ""},
            {"role": "user", "content": "Valid message"}
        ]

        result = validate_history(history)

        self.assertEqual(len(result), 1)
        self.assertEqual(
            result[0]["content"], "Valid message"
        )

    def test_clarification_workflow(self):
        with patch.object(
            agents,
            "diagnosis_agent",
            return_value={
                "category": "general",
                "diagnosis": "Device information missing."
            }
        ), patch.object(
            agents,
            "troubleshooting_agent",
            return_value={
                "knowledge": [],
                "solution": (
                    "CLARIFICATION\n"
                    "Which operating system are you using?"
                )
            }
        ), patch.object(
            agents,
            "review_agent",
            return_value={
                "approved": True,
                "feedback": "APPROVED",
                "validation": {
                    "passed": True,
                    "issues": []
                }
            }
        ), patch.object(
            agents, "support_agent"
        ) as support:

            result = agents.safe_run_workflow(
                "My computer has a problem."
            )

            self.assertEqual(
                result["status"], "clarification"
            )

            self.assertEqual(result["revisions"], 0)

            self.assertIn(
                "operating system", result["message"]
            )

            support.assert_not_called()

    def test_backend_receives_history(self):
        history = [
            {
                "role": "user",
                "content": "My Wi-Fi is not working."
            }
        ]

        with patch(
            "app.safe_run_workflow",
            return_value={
                "status": "clarification",
                "message": "Which device are you using?",
                "revisions": 0,
                "activity": []
            }
        ) as workflow:

            with app.test_client() as client:
                response = client.post(
                    "/chat",
                    json={
                        "message": "It still does not work.",
                        "history": history
                    }
                )

            self.assertEqual(response.status_code, 200)

            workflow.assert_called_once_with(
                "It still does not work.",
                history=history
            )

    def test_empty_message_with_history(self):
        result = agents.safe_run_workflow(
            "",
            history=[
                {
                    "role": "user",
                    "content": "Wi-Fi problem"
                }
            ]
        )

        self.assertEqual(result["status"], "invalid")


    def test_inline_clarification_workflow(self):
        with patch.object(
            agents,
            "diagnosis_agent",
            return_value={
                "category": "general",
                "diagnosis": "Device information missing."
            }
        ), patch.object(
            agents,
            "troubleshooting_agent",
            return_value={
                "knowledge": [],
                "solution": (
                    "CLARIFICATION: "
                    "Which operating system are you using?"
                )
            }
        ), patch.object(
            agents,
            "review_agent",
            return_value={
                "approved": True,
                "feedback": "APPROVED",
                "validation": {
                    "passed": True,
                    "issues": []
                }
            }
        ), patch.object(
            agents, "support_agent"
        ) as support:

            result = agents.safe_run_workflow(
                "My computer has a problem."
            )

            self.assertEqual(
                result["status"], "clarification"
            )

            self.assertEqual(result["revisions"], 0)

            self.assertIn(
                "Which operating system are you using?",
                result["message"]
            )

            self.assertNotIn(
                "CLARIFICATION:", result["message"]
            )

            support.assert_not_called()

    def test_inline_clarification_review(self):
        with patch.object(
            agents,
            "ask_gemini",
            return_value="APPROVED"
        ) as gemini:

            result = agents.review_agent(
                "My computer has a problem.",
                "CLARIFICATION: Which operating system are you using?"
            )

            self.assertTrue(result["approved"])
            self.assertTrue(result["validation"]["passed"])
            gemini.assert_called_once()




if __name__ == "__main__":
    unittest.main()
