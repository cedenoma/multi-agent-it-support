
from agents import safe_run_workflow

problem = (
    "My Windows 11 laptop cannot connect to Wi-Fi, "
    "but my phone connects to the same network."
)

print("=== MULTI-AGENT COLLABORATION TEST ===")
print("User problem:", problem)
print("\nRunning AI agents...\n")

result = safe_run_workflow(problem)

for event in result["activity"]:
    print("Agent:", event["agent"])
    print("Status:", event["status"])

    if "tool" in event:
        print("Tool:", event["tool"])

    if "revision" in event:
        print("Revision:", event["revision"])

    print("-" * 45)

print("\n=== FINAL RESULT ===")
print("Workflow status:", result["status"])
print("Total revisions:", result["revisions"])
print("Message:", result["message"])

if result["status"] == "approved":
    print("\n=== REVIEWED SOLUTION ===")
    print(result["solution"])

    completed_agents = {
        event["agent"] for event in result["activity"]
    }

    required_agents = {
        "Diagnosis Agent",
        "Troubleshooting Agent",
        "Review Agent",
        "Support Agent"
    }

    if required_agents.issubset(completed_agents):
        print("\nCOLLABORATION TEST: PASSED")
    else:
        print("\nCOLLABORATION TEST: FAILED")
else:
    print("\nCOLLABORATION TEST: NOT PASSED")
