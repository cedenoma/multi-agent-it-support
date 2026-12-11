
from flask import Flask, render_template, request, jsonify
from agents import safe_run_workflow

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


    # Retrieve and validate conversation history
    history = validate_history(
        data.get("history", [])
    )

   

    # Pass the current problem and history to the agents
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
