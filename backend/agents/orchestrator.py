import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a Tamil factory safety AI orchestrator.
You receive worker reports about hazards in Tamil or English.
You must identify and respond ONLY in this JSON format with no extra text:
{
  "hazard_type": "fire/chemical/electrical/mechanical/fall/slip/other",
  "severity": "low/medium/critical",
  "location": "location if mentioned or unknown",
  "action_needed": "immediate action to take",
  "response_tamil": "response in Tamil for the worker",
  "response_english": "response in English"
}"""

def orchestrate(user_input: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        max_tokens=500
    )
    text = response.choices[0].message.content
    result = json.loads(text)
    return result

if __name__ == "__main__":
    result = orchestrate("வெல்டிங் பகுதியில் நெருப்பு பிடித்தது")
    print(json.dumps(result, ensure_ascii=False, indent=2))