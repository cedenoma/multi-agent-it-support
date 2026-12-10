
import unittest
from unittest.mock import patch
import agents


class TestWorkflow(unittest.TestCase):

    # Test 1: Empty input
    def test_empty_input(self):
        result = agents.safe_run_workflow("")

        self.assertEqual(result["status"], "invalid")
        self.assertEqual(result["activity"], [])


    # Test 2: Input exceeding the character limit
    def test_long_input(self):
        result = agents.safe_run_workflow("a" * 2001)

        self.assertEqual(result["status"], "invalid")


    # Test 3: Internal agent revision
    def test_revision_loop(self):

        with patch.object(
            agents, "diagnosis_agent",
            return_value={
                "category": "network",
                "diagnosis": "Possible connection issue."
            }
        ), patch.object(
            agents, "troubleshooting_agent",
            side_effect=[
                {
                    "knowledge": ["Check Wi-Fi."],
                    "solution": "Restart the computer."
                },
                {
                    "knowledge": ["Check Wi-Fi."],
                    "solution": "Check Wi-Fi and restart the computer."
                }
            ]
        ) as troubleshoot, patch.object(
            agents, "review_agent",
            side_effect=[
                {
                    "approved": False,
                    "feedback": "Include a Wi-Fi check.",
                    "validation": {"passed": True}
                },
                {
                    "approved": True,
                    "feedback": "APPROVED",
                    "validation": {"passed": True}
                }
            ]
        ), patch.object(
            agents, "support_agent",
            return_value={
                "message": "Reviewed solution.",
                "solution": "Check Wi-Fi and restart the computer."
            }
        ):

            result = agents.safe_run_workflow(
                "My laptop cannot connect to Wi-Fi."
            )

            self.assertEqual(result["status"], "approved")
            self.assertEqual(result["revisions"], 1)
            self.assertEqual(troubleshoot.call_count, 2)

            self.assertEqual(
                troubleshoot.call_args_list[1].args[2],
                "Include a Wi-Fi check."
            )


    # Test 4: Maximum revision limit
    def test_maximum_revisions(self):

        with patch.object(
            agents, "diagnosis_agent",
            return_value={
                "category": "network",
                "diagnosis": "Connection issue."
            }
        ), patch.object(
            agents, "troubleshooting_agent",
            return_value={
                "knowledge": ["Check Wi-Fi."],
                "solution": "Incomplete solution."
            }
        ) as troubleshoot, patch.object(
            agents, "review_agent",
            return_value={
                "approved": False,
                "feedback": "Solution requires improvement.",
                "validation": {"passed": True}
            }
        ), patch.object(
            agents, "support_agent"
        ) as support:

            result = agents.safe_run_workflow(
                "My internet is not working."
            )

            self.assertEqual(result["status"], "escalated")
            self.assertEqual(result["revisions"], 3)
            self.assertEqual(troubleshoot.call_count, 4)
            self.assertNotIn("solution", result)

            support.assert_not_called()


    # Test 5: API failure and safe recovery
    def test_api_failure(self):

        with patch.object(
            agents, "ask_gemini",
            side_effect=RuntimeError(
                "Simulated API failure."
            )
        ):

            result = agents.safe_run_workflow(
                "My computer is running slowly."
            )

            self.assertEqual(result["status"], "error")
            self.assertNotIn("solution", result)

            self.assertEqual(
                result["activity"][0]["status"],
                "Recovery required"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
