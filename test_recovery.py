
import unittest
from unittest.mock import patch, Mock
import agents


class TemporaryAPIError(Exception):
    code = 503


class PermanentAPIError(Exception):
    code = 401


class TestRecovery(unittest.TestCase):

    # Test 1: Recover after a temporary API failure
    def test_temporary_failure_recovery(self):

        response = Mock()
        response.text = "API recovery successful."

        with patch.object(
            agents.client.models,
            "generate_content",
            side_effect=[
                TemporaryAPIError("Service unavailable"),
                response
            ]
        ) as generate, patch.object(
            agents.time, "sleep"
        ) as wait:

            result = agents.ask_gemini("Test request")

            self.assertEqual(
                result, "API recovery successful."
            )

            self.assertEqual(generate.call_count, 2)
            wait.assert_called_once_with(2)


    # Test 2: Stop after maximum retry attempts
    def test_retry_limit(self):

        with patch.object(
            agents.client.models,
            "generate_content",
            side_effect=TemporaryAPIError(
                "Service unavailable"
            )
        ) as generate, patch.object(
            agents.time, "sleep"
        ) as wait:

            with self.assertRaises(RuntimeError):
                agents.ask_gemini("Test request")

            self.assertEqual(generate.call_count, 3)
            self.assertEqual(wait.call_count, 2)


    # Test 3: Do not retry permanent API errors
    def test_permanent_failure(self):

        with patch.object(
            agents.client.models,
            "generate_content",
            side_effect=PermanentAPIError(
                "Unauthorized"
            )
        ) as generate, patch.object(
            agents.time, "sleep"
        ) as wait:

            with self.assertRaises(RuntimeError):
                agents.ask_gemini("Test request")

            self.assertEqual(generate.call_count, 1)
            wait.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
