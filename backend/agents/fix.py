content = """import json
import os
from datetime import datetime

os.makedirs('../dataset', exist_ok=True)

def log_interaction(input_tamil, input_english, hazard_type, severity, response_tamil, response_english, correction_applied=False):
    entry = {
        'input_tamil': input_tamil,
        'input_english': input_english,
        'hazard_type': hazard_type,
        'severity': severity,
        'response_tamil': response_tamil,
        'response_english': response_english,
        'correction_applied': correction_applied,
        'timestamp': datetime.now().isoformat(),
        'language': 'ta',
        'dataset_credit': 'Adaptive Data by Adaption'
    }
    with open('../dataset/interactions.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(entry, ensure_ascii=False) + chr(10))
    return entry
"""

with open("agents/logger.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Done!")