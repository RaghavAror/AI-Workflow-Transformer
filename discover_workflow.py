import pandas as pd
import pm4py

print("Loading log...")

df = pd.read_csv("prepared_log.csv")

# clean columns
df.columns = df.columns.str.strip()

# convert timestamp safely
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

# drop bad rows
df = df.dropna(subset=["timestamp"])

# sort events correctly
df = df.sort_values(["case_id", "timestamp"])

print("Formatting for PM4PY...")

log = pm4py.format_dataframe(
    df,
    case_id="case_id",
    activity_key="activity",
    timestamp_key="timestamp"
)

log = pm4py.convert_to_event_log(log)

print("Discovering workflow...")

model = pm4py.discover_process_tree_inductive(log)

# try showing, fallback to saving
try:
    pm4py.view_process_tree(model)
    pm4py.save_vis_process_tree(model, "workflow.png")
except:
    print("Viewer not available, saving image instead...")
    pm4py.save_vis_process_tree(model, "workflow.png")

print("Done!")
