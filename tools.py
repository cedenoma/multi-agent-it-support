
KNOWLEDGE_BASE = {
    "network": [
        "Check whether Wi-Fi is enabled.",
        "Verify the network connection.",
        "Restart the device and router.",
        "Check whether other devices can connect.",
        "Run the network troubleshooter."
    ],
    "performance": [
        "Check CPU and memory usage.",
        "Close unnecessary applications.",
        "Check available storage space.",
        "Review startup applications.",
        "Run a trusted antivirus scan."
    ],
    "printer": [
        "Check printer power and connections.",
        "Verify the selected printer.",
        "Check the print queue.",
        "Restart the printer.",
        "Check printer driver updates."
    ],
    "software": [
        "Restart the affected application.",
        "Check for software updates.",
        "Verify system requirements.",
        "Record any error messages.",
        "Check official support documentation."
    ],
    "general": [
        "Collect additional problem details.",
        "Identify recent system changes.",
        "Restart the affected device if safe.",
        "Check for error messages.",
        "Contact IT support if necessary."
    ]
}


def classify_problem(problem):
    problem = problem.lower()

    categories = {
        "network": [
            "wifi", "wi-fi", "internet",
            "network", "router", "connection"
        ],
        "performance": [
            "slow", "performance", "freezing",
            "memory", "cpu", "lag"
        ],
        "printer": [
            "printer", "printing", "print",
            "paper", "toner"
        ],
        "software": [
            "software", "application", "app",
            "installation", "program", "update"
        ]
    }

    for category, keywords in categories.items():
        if any(word in problem for word in keywords):
            return category

    return "general"


def retrieve_knowledge(category):
    return KNOWLEDGE_BASE.get(
        category,
        KNOWLEDGE_BASE["general"]
    )


def validate_solution(solution):
    unsafe_patterns = [
        "rm -rf",
        "format c:",
        "delete system32",
        "disable antivirus",
        "disable firewall",
        "share your password",
        "diskpart clean"
    ]

    detected = [
        pattern for pattern in unsafe_patterns
        if pattern in solution.lower()
    ]

    return {
        "passed": len(detected) == 0,
        "issues": detected
    }
