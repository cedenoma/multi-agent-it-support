
from flask import Flask, render_template, request, jsonify
from agents import safe_run_workflow

app = Flask(__name__)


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

    result = safe_run_workflow(problem)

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


@app.route("/health")
def health():
    return jsonify({
        "status": "running",
        "application": "Multi-Agent AI IT Support Assistant"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
