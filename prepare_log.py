import pandas as pd

df = pd.read_csv("event_log.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

df = df.dropna(subset=["timestamp"])

df = df.sort_values(by=["case_id", "timestamp"])

df.to_csv("prepared_log.csv", index=False)

print("Prepared log ready")
