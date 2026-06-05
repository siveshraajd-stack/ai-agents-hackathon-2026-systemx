import os
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

from agents.orchestrator import orchestrate
from agents.hazard_agent import seed_database, find_similar_incidents
from agents.logger import log_interaction

app = FastAPI(title="Tamil Worker Safety AI Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Seed database on startup
seed_database()

class HazardReport(BaseModel):
    text: str

@app.get("/")
def home():
    return {"status": "Tamil Safety Agent Running"}

@app.post("/report")
async def report_hazard(report: HazardReport):
    # Step 1 - Orchestrator analyzes the report
    analysis = orchestrate(report.text)
    
    # Step 2 - Find similar past incidents
    similar = find_similar_incidents(report.text)
    
    # Step 3 - Log to dataset
    log_interaction(
        input_tamil=report.text,
        input_english=analysis.get("response_english", ""),
        hazard_type=analysis.get("hazard_type", "unknown"),
        severity=analysis.get("severity", "unknown"),
        response_tamil=analysis.get("response_tamil", ""),
        response_english=analysis.get("response_english", "")
    )
    
    # Step 4 - Return full response
    return {
        "analysis": analysis,
        "similar_incidents": similar,
        "status": "logged"
    }

@app.post("/correct")
async def correct_response(data: dict):
    log_interaction(
        input_tamil=data.get("input_tamil", ""),
        input_english=data.get("input_english", ""),
        hazard_type=data.get("hazard_type", ""),
        severity=data.get("severity", ""),
        response_tamil=data.get("response_tamil", ""),
        response_english=data.get("response_english", ""),
        correction_applied=True
    )
    return {"status": "correction logged, dataset improved"}