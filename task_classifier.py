import pandas as pd

print("Loading workflow log...")
df = pd.read_csv("prepared_log.csv")

# count activity frequency
activity_counts = df["activity"].value_counts()

# compute avg duration per activity
df["timestamp"] = pd.to_datetime(df["timestamp"])
durations = (
    df.groupby(["case_id", "activity"])["timestamp"]
    .min()
    .reset_index()
)

activity_freq = activity_counts.to_dict()

classification = []

for act in activity_freq:
    freq = activity_freq[act]

    # --- RULES ---
    # High frequency repetitive steps → automatable
    if freq > 100 and any(k in act.lower() for k in ["label","assign","status","close","update"]):
        category = "Fully Automatable"

    # Communication / reasoning tasks → semi automated
    elif any(k in act.lower() for k in ["comment","review","discussion","analysis"]):
        category = "Semi-Automated"

    # Default assumption → manual
    else:
        category = "Manual"

    classification.append({
        "activity": act,
        "frequency": freq,
        "category": category
    })

result = pd.DataFrame(classification)

print("\nTask Classification:")
print(result)

result.to_csv("task_classification.csv", index=False)

print("\nSaved to task_classification.csv")