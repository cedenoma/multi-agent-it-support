
from flask import Flask, render_template, request, jsonify
from agents import safe_run_workflow
from intent import detect_intent

app = Flask(__name__)

# Limit incoming request size
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024

MAX_HISTORY = 10
MAX_MESSAGE_LENGTH = 2000


def validate_history(history):
    if not isinstance(history, list):
        return []

    clean_history = []

    for entry in history[-MAX_HISTORY:]:
        if not isinstance(entry, dict):
            continue

        role = entry.get("role")
        content = entry.get("content")

        if role not in ("user", "assistant"):
            continue

        if not isinstance(content, str):
            continue

        content = content.strip()[:MAX_MESSAGE_LENGTH]

        if content:
            clean_history.append({
                "role": role,
                "content": content
            })

    return clean_history


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "invalid",
            "message": "Invalid request.",
            "revisions": 0,
            "activity": []
        }), 400

    problem = data.get("message", "")

    # Validate the current message
    if not isinstance(problem, str) or not problem.strip():
        return jsonify({
            "status": "invalid",
            "message": "Please describe your computer problem.",
            "revisions": 0,
            "activity": []
        }), 400

    if len(problem) > MAX_MESSAGE_LENGTH:
        return jsonify({
            "status": "invalid",
            "message": "Please shorten your problem description.",
            "revisions": 0,
            "activity": []
        }), 400

    # Retrieve and validate conversation history
    history = validate_history(
        data.get("history", [])
    )

    # Detect conversational intent before using AI agents
    intent = detect_intent(problem)

    conversational_responses = {
        "greeting": (
            "Hello! How can I help you with your "
            "computer or IT problem today?"
        ),
        "acknowledgment": (
            "You're very welcome! Let me know if you "
            "need any further assistance."
        ),
        "closure": (
            "Thank you for using the IT Support Assistant! "
            "Your support session is now complete. "
            "Feel free to reach out if you need help again."
        )
    }

    # Handle simple messages without Gemini API calls
    if intent in conversational_responses:

        status = (
            "closed" if intent == "closure"
            else intent
        )

        return jsonify({
            "status": status,
            "message": conversational_responses[intent],
            "revisions": 0,
            "activity": [
                {
                    "agent": "Workflow Controller",
                    "tool": "detect_intent",
                    "status": "Completed",
                    "output": {
                        "intent": intent,
                        "gemini_api_calls": 0
                    }
                }
            ]
        })

    # Pass troubleshooting requests to the AI agents
    result = safe_run_workflow(
        problem,
        history=history
    )

    # Prevent unreviewed instructions from appearing
    # as actionable solutions in the activity panel.
    for event in result.get("activity", []):
        output = event.get("output")

        if isinstance(output, dict):
            output.pop("solution", None)

            if event["agent"] == "Support Agent":
                output.pop("message", None)

    if result["status"] == "invalid":
        return jsonify(result), 400

    if result["status"] == "error":
        return jsonify(result), 503

    return jsonify(result)


@app.errorhandler(413)
def request_too_large(error):
    return jsonify({
        "status": "invalid",
        "message": "Request is too large.",
        "revisions": 0,
        "activity": []
    }), 413


@app.route("/health")
def health():
    return jsonify({
        "status": "running",
        "application": "Multi-Agent AI IT Support Assistant"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
