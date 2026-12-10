
from tools import (
    classify_problem,
    retrieve_knowledge,
    validate_solution
)

print("=== DIAGNOSTIC TOOL TESTS ===")

# Test 1: Problem classification
category = classify_problem("My Wi-Fi is not working")

assert category == "network"
print("TEST 1: Problem classification - PASSED")
print("Detected category:", category)

# Test 2: Knowledge retrieval
knowledge = retrieve_knowledge(category)

assert len(knowledge) > 0
print("\nTEST 2: Knowledge retrieval - PASSED")

for step in knowledge:
    print("-", step)

# Test 3: Safe solution validation
safe = validate_solution("Restart your router.")

assert safe["passed"] is True
print("\nTEST 3: Safe solution validation - PASSED")

# Test 4: Unsafe solution detection
unsafe = validate_solution("Disable antivirus.")

assert unsafe["passed"] is False
print("\nTEST 4: Unsafe solution detection - PASSED")
print("Detected issues:", unsafe["issues"])

print("\nALL 4 TOOL TESTS PASSED")
