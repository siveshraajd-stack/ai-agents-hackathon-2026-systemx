import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

from agents.hazard_agent import seed_database, find_similar_incidents
from agents.orchestrator import orchestrate
from agents.logger import log_interaction

app = Flask(__name__)
CORS(app)

seed_database()
print("Server ready!")

@app.route("/")
def home():
    return jsonify({"status": "Tamil Safety Agent Running"})

@app.route("/report", methods=["POST"])
def report_hazard():
    data = request.json
    text = data.get("text", "")
    analysis = orchestrate(text)
    similar = find_similar_incidents(text)
    log_interaction(
        input_tamil=text,
        input_english=analysis.get("response_english", ""),
        hazard_type=analysis.get("hazard_type", "unknown"),
        severity=analysis.get("severity", "unknown"),
        response_tamil=analysis.get("response_tamil", ""),
        response_english=analysis.get("response_english", "")
    )
    return jsonify({"analysis": analysis, "status": "logged"})

@app.route("/correct", methods=["POST"])
def correct_response():
    data = request.json
    log_interaction(
        input_tamil=data.get("input_tamil", ""),
        input_english=data.get("input_english", ""),
        hazard_type=data.get("hazard_type", ""),
        severity=data.get("severity", ""),
        response_tamil=data.get("response_tamil", ""),
        response_english=data.get("response_english", ""),
        correction_applied=True
    )
    return jsonify({"status": "correction logged"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)