from flask import Flask, request, jsonify
from dotenv import load_dotenv
import logging

from agent import run_agent

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Basic logging
logging.basicConfig(level=logging.INFO)

@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json(force=True)

        query = data.get("query")
        session_id = data.get("session_id", "default")

        if len(query) > 500:
            return jsonify({"error": "query must be less than 500 characters"}), 400

        if not query:
            return jsonify({"error": "query is required"}), 400

        logging.info(f"Received query: {query}")

        response = run_agent(query, session_id)
        return jsonify(response)

    except Exception as e:
        logging.exception("Error processing request")
        return jsonify({"error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    # Azure uses PORT env var
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)