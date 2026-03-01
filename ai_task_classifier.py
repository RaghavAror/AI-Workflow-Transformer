import pandas as pd
import requests
import json
import re
import time

print("Loading workflow log...")

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv("prepared_log.csv")
counts = df["activity"].value_counts()
activities = list(counts.index)

# -----------------------------
# Prompt
# -----------------------------
prompt = f"""
You are a workflow automation engineer.

Classify each activity into ONE of these:
Manual
Semi-Automated
Fully Automatable

Definitions:
Manual = requires human judgement or decision
Semi-Automated = AI can assist but human needed
Fully Automatable = repetitive system action

Activities:
{activities}

IMPORTANT:
Return ONLY JSON.
No explanations.
No markdown.
No text before or after.

Example format:
{{"created":"Manual","assigned":"Fully Automatable"}}
"""

# -----------------------------
# Call Ollama
# -----------------------------
print("Calling local AI...")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "system": "Return ONLY JSON. Never explain.",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1
        }
    },
    timeout=120
)

text = response.json()["response"].strip()

# -----------------------------
# Clean LLM output
# -----------------------------
def extract_json(text):
    # remove markdown blocks
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # find first JSON object
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        return match.group()
    return None

json_text = extract_json(text)

# -----------------------------
# Parse JSON safely
# -----------------------------
mapping = {}

if json_text:
    try:
        mapping = json.loads(json_text)
    except Exception as e:
        print("⚠ JSON parsing failed once, retrying...")

        time.sleep(2)

        # retry once
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "system": "Return ONLY valid JSON mapping activity to category.",
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0}
            }
        )

        text = response.json()["response"]
        json_text = extract_json(text)

        if json_text:
            try:
                mapping = json.loads(json_text)
            except:
                print("❌ Still invalid JSON. Showing raw output:")
                print(text)
                mapping = {}
else:
    print("❌ Could not detect JSON in response")
    print(text)

# -----------------------------
# Build output table
# -----------------------------
rows = []

for act in activities:
    rows.append({
        "activity": act,
        "frequency": counts[act],
        "category": mapping.get(act, "Manual")
    })

out = pd.DataFrame(rows)
out.to_csv("task_classification.csv", index=False)

print("✅ AI classification saved to task_classification.csv")