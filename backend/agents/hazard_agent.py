INCIDENTS = [
    {"id": "001", "text": "Fire in welding area", "hazard": "fire", "severity": "critical", "action": "Evacuate immediately, call 101"},
    {"id": "002", "text": "Chemical leak detected", "hazard": "chemical", "severity": "critical", "action": "Evacuate, wear PPE"},
    {"id": "003", "text": "Electric wire fell", "hazard": "electrical", "severity": "critical", "action": "Do not touch, isolate power"},
    {"id": "004", "text": "Worker fell from height", "hazard": "fall", "severity": "critical", "action": "Call ambulance"},
    {"id": "005", "text": "Hand caught in machine", "hazard": "mechanical", "severity": "critical", "action": "Emergency stop"},
    {"id": "006", "text": "Smoke visible", "hazard": "fire", "severity": "medium", "action": "Alert supervisor"},
    {"id": "007", "text": "Oil spill on floor", "hazard": "slip", "severity": "medium", "action": "Cordon area"},
    {"id": "008", "text": "Worker breathing difficulty", "hazard": "chemical", "severity": "critical", "action": "Fresh air, call ambulance"},
    {"id": "009", "text": "Loud noise from machine", "hazard": "mechanical", "severity": "low", "action": "Stop machine"},
    {"id": "010", "text": "Safety door not opening", "hazard": "evacuation", "severity": "medium", "action": "Find alternate exit"}
]

def seed_database():
    print("Database ready with", len(INCIDENTS), "incidents")

def find_similar_incidents(query, n=3):
    query_lower = query.lower()
    results = []
    for inc in INCIDENTS:
        if any(word in query_lower for word in inc["text"].lower().split()):
            results.append(inc)
    return results[:n] if results else INCIDENTS[:n]