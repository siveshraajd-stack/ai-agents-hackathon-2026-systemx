import http.server
import json
import os
from dotenv import load_dotenv

load_dotenv()

from agents.hazard_agent import seed_database, find_similar_incidents
from agents.orchestrator import orchestrate
from agents.logger import log_interaction

try:
    seed_database()
except:
    print("Seed skipped")

class SafetyHandler(http.server.BaseHTTPRequestHandler):
    def send_cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors()
        self.end_headers()

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.send_cors()
        self.end_headers()
        self.wfile.write(json.dumps({"status": "Tamil Safety Agent Running"}).encode())

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        if self.path == "/report":
            text = body.get("text", "")
            analysis = orchestrate(text)
            log_interaction(
                input_tamil=text,
                input_english=analysis.get("response_english", ""),
                hazard_type=analysis.get("hazard_type", "unknown"),
                severity=analysis.get("severity", "unknown"),
                response_tamil=analysis.get("response_tamil", ""),
                response_english=analysis.get("response_english", "")
            )
            result = {"analysis": analysis, "status": "logged"}
        elif self.path == "/correct":
            log_interaction(
                input_tamil=body.get("input_tamil", ""),
                input_english=body.get("input_english", ""),
                hazard_type=body.get("hazard_type", ""),
                severity=body.get("severity", ""),
                response_tamil=body.get("response_tamil", ""),
                response_english=body.get("response_english", ""),
                correction_applied=True
            )
            result = {"status": "correction logged"}
        else:
            result = {"error": "not found"}
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.send_cors()
        self.end_headers()
        self.wfile.write(json.dumps(result, ensure_ascii=False).encode("utf-8"))

    def log_message(self, format, *args):
        print(format % args)

print("Tamil Safety Agent starting on port 8000...")
http.server.HTTPServer(("0.0.0.0", 8000), SafetyHandler).serve_forever()