import pandas as pd
import pm4py

print("Loading prepared log...")

df = pd.read_csv("prepared_log.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df = df.dropna(subset=["timestamp"])
df = df.sort_values(["case_id","timestamp"])

# --- convert to PM4PY log ---
log = pm4py.format_dataframe(
    df,
    case_id="case_id",
    activity_key="activity",
    timestamp_key="timestamp"
)

log = pm4py.convert_to_event_log(log)

# =====================================================
# 1️⃣ CASE DURATIONS
# =====================================================
case_times = df.groupby("case_id")["timestamp"].agg(["min","max"])
case_times["duration_hours"] = (
    case_times["max"] - case_times["min"]
).dt.total_seconds()/3600

case_times = case_times[case_times["duration_hours"] > 0]

avg_time = case_times["duration_hours"].mean()
median_time = case_times["duration_hours"].median()
max_time = case_times["duration_hours"].max()

print("\n=== Case Performance ===")
print("Average completion time (hours):", avg_time)
print("Median completion time (hours):", median_time)
print("Longest case (hours):", max_time)

# save for dashboard
case_times.to_csv("case_durations.csv")

# =====================================================
# 2️⃣ REAL BOTTLENECK DETECTION (TRANSITION DELAYS)
# =====================================================
print("\nDetecting transition delays...")

performance_dfg, start_acts, end_acts = pm4py.discover_performance_dfg(log)

transition_delays = []

for (a,b), perf in performance_dfg.items():

    # handle both numeric and dict outputs
    if isinstance(perf, dict):
        delay_seconds = perf.get("mean", list(perf.values())[0])
    else:
        delay_seconds = perf

    delay_hours = delay_seconds / 3600

    transition_delays.append((a,b,delay_hours))


transition_delays = sorted(
    transition_delays,
    key=lambda x: x[2],
    reverse=True
)

print("\n=== Top Workflow Bottlenecks ===")
for a,b,d in transition_delays[:5]:
    print(f"{a} → {b} : {d:.2f} hours")

# save transitions
trans_df = pd.DataFrame(
    transition_delays,
    columns=["from","to","avg_delay_hours"]
)
trans_df.to_csv("transition_delays.csv", index=False)

# =====================================================
# 3️⃣ WAIT TIME BEFORE FIRST RESPONSE
# =====================================================
print("\nDetecting first-response delays...")

first_response_times = []

for case_id, group in df.groupby("case_id"):
    group = group.sort_values("timestamp")
    if len(group) > 1:
        wait = (group.iloc[1]["timestamp"] - group.iloc[0]["timestamp"]).total_seconds()/3600
        first_response_times.append(wait)

if first_response_times:
    avg_wait = sum(first_response_times)/len(first_response_times)
    print("Average first response delay (hours):", avg_wait)

# =====================================================
# 4️⃣ AUTOMATION CANDIDATES (SMART LOGIC)
# =====================================================
print("\nDetecting automation candidates...")

activity_counts = df["activity"].value_counts()
total_cases = df["case_id"].nunique()

automation_candidates = []

for act in activity_counts.index:
    freq = activity_counts[act]
    coverage = freq / total_cases

    # automation heuristic:
    if freq > 20 and coverage > 0.3:
        automation_candidates.append(
            f"{act} occurs {freq} times across {coverage:.0%} of cases"
        )

print("\n=== Automation Candidates ===")
for r in automation_candidates:
    print("-", r)

# =====================================================
# 5️⃣ PRODUCTIVITY IMPROVEMENT SIMULATION
# =====================================================
improved_time = avg_time * 0.7
gain = ((avg_time - improved_time) / avg_time) * 100

print("\n=== Automation Simulation ===")
print("New avg time:", improved_time)
print("Productivity gain (%):", gain)

print("\nAnalysis complete.")
