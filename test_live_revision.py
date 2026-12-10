
from unittest.mock import patch
import agents

problem = (
    "My Windows 11 laptop cannot connect to Wi-Fi. "
    "I already restarted the laptop and router, "
    "but the problem continues. My phone connects "
    "to the same network without any issues."
)

original_troubleshooting = agents.troubleshooting_agent

# Supply an incomplete initial draft for testing.
# All subsequent revisions use the real AI agent.
def controlled_troubleshooting(
    problem, diagnosis, feedback=""
):
    if not feedback:
        return {
            "knowledge": agents.retrieve_knowledge(
                diagnosis["category"]
            ),
            "solution": "Restart your laptop."
        }

    return original_troubleshooting(
        problem, diagnosis, feedback
    )


print("=== CONTROLLED LIVE REVISION TEST ===")
print("Problem:", problem)
print("Initial test draft: Restart your laptop.")
print("Review and revision: Live Gemini API")
print("\nRunning agent workflow...\n")

with patch.object(
    agents,
    "troubleshooting_agent",
    side_effect=controlled_troubleshooting
):
    result = agents.safe_run_workflow(problem)


for event in result["activity"]:

    print("Agent:", event["agent"])
    print("Status:", event["status"])

    if "tool" in event:
        print("Tool:", event["tool"])

    if "revision" in event:
        print("Revision:", event["revision"])

    if event["agent"] == "Review Agent":
        print("Reviewer feedback:")
        print(event["output"]["feedback"])

    print("-" * 45)


print("\n=== FINAL RESULT ===")
print("Workflow status:", result["status"])
print("Total revisions:", result["revisions"])

if result["status"] == "approved":
    print("\n=== FINAL REVIEWED SOLUTION ===")
    print(result["solution"])


if (
    result["status"] == "approved"
    and result["revisions"] >= 1
):
    print("\nLIVE REVISION TEST: PASSED")
else:
    print("\nLIVE REVISION TEST: NOT PASSED")
