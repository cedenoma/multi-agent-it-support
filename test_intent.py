
import unittest
from unittest.mock import patch

from intent import detect_intent
from app import app


class TestIntent(unittest.TestCase):

    def test_greeting(self):
        self.assertEqual(
            detect_intent("Hello!"),
            "greeting"
        )

    def test_acknowledgment(self):
        self.assertEqual(
            detect_intent("Thank you for your help!"),
            "acknowledgment"
        )

    def test_session_closure(self):
        self.assertEqual(
            detect_intent("Nevermind, I found the solution."),
            "closure"
        )

    def test_negative_resolution(self):
        self.assertEqual(
            detect_intent("I haven't fixed it."),
            "troubleshooting"
        )

    def test_thanks_with_unresolved_problem(self):
        self.assertEqual(
            detect_intent("Thanks, but it still doesn't work."),
            "troubleshooting"
        )

    def test_regular_troubleshooting(self):
        self.assertEqual(
            detect_intent("My printer is not working."),
            "troubleshooting"
        )

    def test_conversational_backend(self):
        messages = [
            ("Hello!", "greeting"),
            ("Thank you for your help!", "acknowledgment"),
            ("I found the solution.", "closed")
        ]

        with patch("app.safe_run_workflow") as workflow:

            with app.test_client() as client:

                for message, expected_status in messages:

                    with self.subTest(message=message):

                        response = client.post(
                            "/chat",
                            json={"message": message}
                        )

                        result = response.get_json()

                        self.assertEqual(
                            response.status_code, 200
                        )

                        self.assertEqual(
                            result["status"],
                            expected_status
                        )

                        self.assertEqual(
                            result["revisions"], 0
                        )

                        self.assertNotIn(
                            "solution", result
                        )

                        self.assertEqual(
                            result["activity"][0]["output"]
                            ["gemini_api_calls"], 0
                        )

            workflow.assert_not_called()

    def test_troubleshooting_backend(self):
        with patch(
            "app.safe_run_workflow",
            return_value={
                "status": "clarification",
                "message": "Which printer are you using?",
                "revisions": 0,
                "activity": []
            }
        ) as workflow:

            with app.test_client() as client:

                response = client.post(
                    "/chat",
                    json={
                        "message": "My printer is not working."
                    }
                )

            self.assertEqual(response.status_code, 200)

            self.assertEqual(
                response.get_json()["status"],
                "clarification"
            )

            workflow.assert_called_once_with(
                "My printer is not working.",
                history=[]
            )


if __name__ == "__main__":
    unittest.main()
