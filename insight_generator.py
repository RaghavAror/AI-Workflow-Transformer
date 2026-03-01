import pandas as pd

df = pd.read_csv("case_durations.csv")

avg = df["duration_hours"].mean()
maxd = df["duration_hours"].max()

prompt = f"""
You are a workflow analyst.
Average issue resolution time is {avg:.2f} hours.
Longest issue took {maxd:.2f} hours.

Explain:
1. What this means for productivity
2. What can be automated
3. Suggestions to improve workflow
"""

print("\n--- AI Insight Prompt ---")
print(prompt)
