# import requests
# import pandas as pd
# import os
# import json
# import textwrap

# # ─────────────────────────────────────────────
# # UTILITY
# # ─────────────────────────────────────────────

# def print_section(title: str) -> None:
#     width = 60
#     print(f"\n{'─' * width}")
#     print(f"  {title}")
#     print(f"{'─' * width}")


# def wrap(text: str, indent: int = 4) -> str:
#     """Word-wrap long lines with consistent indentation."""
#     prefix = " " * indent
#     return "\n".join(
#         textwrap.fill(line, width=90, initial_indent=prefix, subsequent_indent=prefix)
#         if line.strip() else ""
#         for line in text.splitlines()
#     )


# # ─────────────────────────────────────────────
# # LOAD DATA
# # ─────────────────────────────────────────────

# print_section("LOADING WORKFLOW DATA")

# for fname in ("case_durations.csv", "task_classification.csv"):
#     if not os.path.exists(fname):
#         print(f"  ✗  {fname} not found — run analysis.py first")
#         exit(1)

# df  = pd.read_csv("case_durations.csv")
# cls = pd.read_csv("task_classification.csv")

# required_cols_df  = {"duration_hours"}
# required_cols_cls = {"activity", "category", "frequency"}

# if not required_cols_df.issubset(df.columns):
#     print(f"  ✗  case_durations.csv is missing columns: {required_cols_df - set(df.columns)}")
#     exit(1)

# if not required_cols_cls.issubset(cls.columns):
#     print(f"  ✗  task_classification.csv is missing columns: {required_cols_cls - set(cls.columns)}")
#     exit(1)

# # ─────────────────────────────────────────────
# # COMPUTE STATS
# # ─────────────────────────────────────────────

# avg    = df["duration_hours"].mean()
# median = df["duration_hours"].median()
# maxd   = df["duration_hours"].max()
# mind   = df["duration_hours"].min()
# std    = df["duration_hours"].std()
# total  = len(df)

# # Percentile-based bottleneck identification
# p75 = df["duration_hours"].quantile(0.75)
# p90 = df["duration_hours"].quantile(0.90)
# bottleneck_cases = df[df["duration_hours"] >= p90].shape[0]

# print(f"  ✓  Loaded {total} cases, {len(cls)} activity types")
# print(f"     Avg: {avg:.2f}h  |  Median: {median:.2f}h  |  Max: {maxd:.2f}h")
# print(f"     P75: {p75:.2f}h  |  P90: {p90:.2f}h  |  Std Dev: {std:.2f}h")
# print(f"     Cases above P90 (bottlenecks): {bottleneck_cases}")

# # ─────────────────────────────────────────────
# # BUILD ENRICHED ACTIVITY CONTEXT
# # ─────────────────────────────────────────────

# cls_sorted = cls.sort_values("frequency", ascending=False)

# # Separate by category for better prompt context
# automatable = cls_sorted[cls_sorted["category"].str.lower() == "automatable"]
# assistable  = cls_sorted[cls_sorted["category"].str.lower() == "assistable"]
# manual      = cls_sorted[cls_sorted["category"].str.lower() == "manual"]

# def fmt_activities(group: pd.DataFrame) -> str:
#     lines = []
#     for _, row in group.iterrows():
#         lines.append(
#             f"  • {row['activity']:35s}  freq={int(row['frequency']):>4d}"
#         )
#     return "\n".join(lines) if lines else "  (none)"

# activity_block = f"""
# [AUTOMATABLE — rule-based, no judgment needed]
# {fmt_activities(automatable)}

# [ASSISTABLE — benefits from AI but needs human review]
# {fmt_activities(assistable)}

# [MANUAL — requires human decision or physical action]
# {fmt_activities(manual)}
# """.strip()

# # ─────────────────────────────────────────────
# # PROMPT — carefully engineered for quality output
# # ─────────────────────────────────────────────

# prompt = f"""
# You are a senior workflow automation engineer with expertise in business process optimization,
# RPA (Robotic Process Automation), and Python scripting.

# ═══════════════════════════════════════════════════════
# PROCESS METRICS
# ═══════════════════════════════════════════════════════
# Total cases analysed   : {total}
# Average duration       : {avg:.2f} hours
# Median duration        : {median:.2f} hours
# Std deviation          : {std:.2f} hours
# 75th percentile        : {p75:.2f} hours
# 90th percentile        : {p90:.2f} hours  ← bottleneck threshold
# Maximum duration       : {maxd:.2f} hours
# Cases above P90        : {bottleneck_cases} ({100*bottleneck_cases/total:.1f}% of all cases)

# ═══════════════════════════════════════════════════════
# WORKFLOW ACTIVITY INVENTORY
# ═══════════════════════════════════════════════════════
# {activity_block}

# ═══════════════════════════════════════════════════════
# YOUR TASK
# ═══════════════════════════════════════════════════════
# Analyse the data above and select exactly 3 steps that are the best candidates for
# automation — prioritise high-frequency automatable steps first. For each step, produce
# a detailed, production-quality output using EXACTLY the format below. Do NOT add any
# text before the first STEP block or after the last script.

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP: <exact activity name from the list>

# WHY:
# Write 3–4 sentences explaining: (1) why this step is a strong automation candidate based
# on its frequency and category, (2) what specific pain points or inefficiencies it creates
# in the current workflow, and (3) what concrete business benefit automating it will deliver
# (e.g. hours saved per week, error reduction, faster throughput).

# ESTIMATED SAVINGS:
#   Cases/week automated : <realistic number>
#   Time saved/case      : <minutes>
#   Hours saved/week     : <number>

# SCRIPT:
# ```python
# # ── Automation: <activity name> ──────────────────────────────────────────────
# # Purpose   : <one-line purpose>
# # Trigger   : <how this would be invoked: scheduler / event / API call>
# # Author    : AI Workflow Engine (auto-generated)
# # ─────────────────────────────────────────────────────────────────────────────

# import logging
# from dataclasses import dataclass
# from typing import Optional

# logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
# logger = logging.getLogger(__name__)


# @dataclass
# class TaskResult:
#     success: bool
#     message: str
#     case_id: Optional[str] = None


# def automate_<snake_case_name>(case_id: str, **kwargs) -> TaskResult:
#     \"\"\"
#     Automates <activity name>.

#     Args:
#         case_id: Unique identifier for the workflow case.
#         **kwargs: Additional parameters (e.g. document path, user email).

#     Returns:
#         TaskResult with success status and descriptive message.
#     \"\"\"
#     logger.info("Starting automation for case %s", case_id)

#     try:
#         # ── Step 1: Validate inputs ──────────────────────────────────────────
#         if not case_id:
#             return TaskResult(success=False, message="case_id is required", case_id=case_id)

#         # ── Step 2: Core automation logic ────────────────────────────────────
#         # TODO: replace placeholder logic with real integration
#         # e.g. call an internal API, read/write a database, trigger an RPA bot
#         result_data = {{"case_id": case_id, "status": "processed"}}

#         # ── Step 3: Post-processing / notifications ──────────────────────────
#         logger.info("Automation complete for case %s — result: %s", case_id, result_data)
#         return TaskResult(success=True, message="Automation completed successfully", case_id=case_id)

#     except Exception as exc:
#         logger.error("Automation failed for case %s: %s", case_id, exc)
#         return TaskResult(success=False, message=str(exc), case_id=case_id)


# if __name__ == "__main__":
#     # Example execution
#     test_result = automate_<snake_case_name>(case_id="CASE-001")
#     print(test_result)
# ```
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# Repeat the block above for all 3 steps. Customise EVERY script so each one reflects the
# actual logic for that specific activity — do not produce three identical scripts.
# Use realistic variable names, meaningful comments, and proper error handling throughout.
# """

# # ─────────────────────────────────────────────
# # CALL OLLAMA
# # ─────────────────────────────────────────────

# print_section("CALLING OLLAMA (llama3)")
# print("  This may take 30–120 seconds depending on your hardware...\n")

# try:
#     response = requests.post(
#         "http://localhost:11434/api/generate",
#         json={
#             "model": "llama3",
#             "system": (
#                 "You are a precise workflow automation engineer. "
#                 "You output structured automation reports with real Python code. "
#                 "You never give generic advice. Every response must match the exact format requested. "
#                 "Scripts must be functional, well-commented, and specific to the activity described."
#             ),
#             "prompt": prompt,
#             "stream": False,
#             "options": {
#                 "temperature": 0.15,   # low = more deterministic, structured output
#                 "top_p": 0.9,
#                 "repeat_penalty": 1.15  # reduces repetitive boilerplate
#             }
#         },
#         timeout=180  # generous timeout for longer, richer responses
#     )

# except requests.exceptions.ConnectionError:
#     print("  ✗  Could not connect to Ollama.")
#     print("     Make sure Ollama is running:  ollama serve")
#     print("     And the model is pulled:      ollama pull llama3")
#     exit(1)

# except requests.exceptions.Timeout:
#     print("  ✗  Ollama timed out after 180 s.")
#     print("     Try a smaller model (e.g. llama3:8b) or increase timeout.")
#     exit(1)

# # ─────────────────────────────────────────────
# # PARSE & VALIDATE RESPONSE
# # ─────────────────────────────────────────────

# if response.status_code != 200:
#     print(f"  ✗  Ollama returned HTTP {response.status_code}")
#     print(f"     Response: {response.text[:500]}")
#     exit(1)

# try:
#     raw = response.json()
# except json.JSONDecodeError:
#     print("  ✗  Ollama response was not valid JSON")
#     exit(1)

# result = raw.get("response", "").strip()

# if not result:
#     print("  ✗  Ollama returned an empty response")
#     print("     Check: ollama run llama3  to verify the model works interactively")
#     exit(1)

# # Basic quality check — ensure at least 2 STEP blocks were returned
# step_count = result.count("STEP:")
# if step_count < 2:
#     print(f"  ⚠  Warning: only {step_count} STEP block(s) found in response.")
#     print("     The model may not have followed the format. Output saved anyway.\n")
# else:
#     print(f"  ✓  Received {step_count} automation step(s) from model")

# # ─────────────────────────────────────────────
# # DISPLAY OUTPUT
# # ─────────────────────────────────────────────

# print_section("AUTOMATION ANALYSIS OUTPUT")
# print(result)

# # ─────────────────────────────────────────────
# # SAVE OUTPUT
# # ─────────────────────────────────────────────

# output_path = "ai_automation_output.txt"

# header = f"""# ══════════════════════════════════════════════════════════════════
# # AI Workflow Automation Report
# # ══════════════════════════════════════════════════════════════════
# # Generated by  : ollama_insights.py
# # Model         : llama3 (via Ollama)
# # Cases analysed: {total}
# # Avg duration  : {avg:.2f} h  |  P90: {p90:.2f} h  |  Max: {maxd:.2f} h
# # Bottlenecks   : {bottleneck_cases} cases above P90 ({100*bottleneck_cases/total:.1f}%)
# # ══════════════════════════════════════════════════════════════════

# """

# with open(output_path, "w", encoding="utf-8") as f:
#     f.write(header)
#     f.write(result)
#     f.write("\n")

# print_section("DONE")
# print(f"  ✓  Report saved to  {output_path}")
# print(f"  ✓  Reload the Streamlit dashboard to see the generated scripts")


import requests
import pandas as pd
import os
import json
import textwrap

# ─────────────────────────────────────────────
# UTILITY
# ─────────────────────────────────────────────

def print_section(title: str) -> None:
    width = 60
    print(f"\n{'─' * width}")
    print(f"  {title}")
    print(f"{'─' * width}")


def wrap(text: str, indent: int = 4) -> str:
    """Word-wrap long lines with consistent indentation."""
    prefix = " " * indent
    return "\n".join(
        textwrap.fill(line, width=90, initial_indent=prefix, subsequent_indent=prefix)
        if line.strip() else ""
        for line in text.splitlines()
    )


# ─────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────

print_section("LOADING WORKFLOW DATA")

for fname in ("case_durations.csv", "task_classification.csv"):
    if not os.path.exists(fname):
        print(f"  ✗  {fname} not found — run analysis.py first")
        exit(1)

df  = pd.read_csv("case_durations.csv")
cls = pd.read_csv("task_classification.csv")

required_cols_df  = {"duration_hours"}
required_cols_cls = {"activity", "category", "frequency"}

if not required_cols_df.issubset(df.columns):
    print(f"  ✗  case_durations.csv is missing columns: {required_cols_df - set(df.columns)}")
    exit(1)

if not required_cols_cls.issubset(cls.columns):
    print(f"  ✗  task_classification.csv is missing columns: {required_cols_cls - set(cls.columns)}")
    exit(1)

# ─────────────────────────────────────────────
# COMPUTE STATS
# ─────────────────────────────────────────────

avg    = df["duration_hours"].mean()
median = df["duration_hours"].median()
maxd   = df["duration_hours"].max()
mind   = df["duration_hours"].min()
std    = df["duration_hours"].std()
total  = len(df)

# Percentile-based bottleneck identification
p75 = df["duration_hours"].quantile(0.75)
p90 = df["duration_hours"].quantile(0.90)
bottleneck_cases = df[df["duration_hours"] >= p90].shape[0]

print(f"  ✓  Loaded {total} cases, {len(cls)} activity types")
print(f"     Avg: {avg:.2f}h  |  Median: {median:.2f}h  |  Max: {maxd:.2f}h")
print(f"     P75: {p75:.2f}h  |  P90: {p90:.2f}h  |  Std Dev: {std:.2f}h")
print(f"     Cases above P90 (bottlenecks): {bottleneck_cases}")

# ─────────────────────────────────────────────
# BUILD ENRICHED ACTIVITY CONTEXT
# ─────────────────────────────────────────────

cls_sorted = cls.sort_values("frequency", ascending=False)

# Separate by category for better prompt context
automatable = cls_sorted[cls_sorted["category"].str.lower() == "automatable"]
assistable  = cls_sorted[cls_sorted["category"].str.lower() == "assistable"]
manual      = cls_sorted[cls_sorted["category"].str.lower() == "manual"]

def fmt_activities(group: pd.DataFrame) -> str:
    lines = []
    for _, row in group.iterrows():
        lines.append(
            f"  • {row['activity']:35s}  freq={int(row['frequency']):>4d}"
        )
    return "\n".join(lines) if lines else "  (none)"

activity_block = f"""
[AUTOMATABLE — rule-based, no judgment needed]
{fmt_activities(automatable)}

[ASSISTABLE — benefits from AI but needs human review]
{fmt_activities(assistable)}

[MANUAL — requires human decision or physical action]
{fmt_activities(manual)}
""".strip()

# ─────────────────────────────────────────────
# PROMPT — carefully engineered for quality output
# ─────────────────────────────────────────────

prompt = f"""
You are a senior workflow automation engineer with expertise in business process optimization,
RPA (Robotic Process Automation), and Python scripting.

═══════════════════════════════════════════════════════
PROCESS METRICS
═══════════════════════════════════════════════════════
Total cases analysed   : {total}
Average duration       : {avg:.2f} hours
Median duration        : {median:.2f} hours
Std deviation          : {std:.2f} hours
75th percentile        : {p75:.2f} hours
90th percentile        : {p90:.2f} hours  ← bottleneck threshold
Maximum duration       : {maxd:.2f} hours
Cases above P90        : {bottleneck_cases} ({100*bottleneck_cases/total:.1f}% of all cases)

═══════════════════════════════════════════════════════
WORKFLOW ACTIVITY INVENTORY
═══════════════════════════════════════════════════════
{activity_block}

═══════════════════════════════════════════════════════
YOUR TASK
═══════════════════════════════════════════════════════
Analyse the data above and select exactly 3 steps that are the best candidates for
automation — prioritise high-frequency automatable steps first. For each step, produce
a detailed, production-quality output using EXACTLY the format below. Do NOT add any
text before the first STEP block or after the last script.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP: <exact activity name from the list>

WHY:
Write 3–4 sentences explaining: (1) why this step is a strong automation candidate based
on its frequency and category, (2) what specific pain points or inefficiencies it creates
in the current workflow, and (3) what concrete business benefit automating it will deliver
(e.g. hours saved per week, error reduction, faster throughput).

ESTIMATED SAVINGS:
  Cases/week automated : <realistic number>
  Time saved/case      : <minutes>
  Hours saved/week     : <number>

SCRIPT:
```python
# ── Automation: <activity name> ──────────────────────────────────────────────
# Purpose   : <one-line purpose>
# Trigger   : <how this would be invoked: scheduler / event / API call>
# Author    : AI Workflow Engine (auto-generated)
# ─────────────────────────────────────────────────────────────────────────────

import logging
from dataclasses import dataclass
from typing import Optional

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


@dataclass
class TaskResult:
    success: bool
    message: str
    case_id: Optional[str] = None


def automate_<snake_case_name>(case_id: str, **kwargs) -> TaskResult:
    \"\"\"
    Automates <activity name>.

    Args:
        case_id: Unique identifier for the workflow case.
        **kwargs: Additional parameters (e.g. document path, user email).

    Returns:
        TaskResult with success status and descriptive message.
    \"\"\"
    logger.info("Starting automation for case %s", case_id)

    try:
        # ── Step 1: Validate inputs ──────────────────────────────────────────
        if not case_id:
            return TaskResult(success=False, message="case_id is required", case_id=case_id)

        # ── Step 2: Core automation logic ────────────────────────────────────
        # TODO: replace placeholder logic with real integration
        # e.g. call an internal API, read/write a database, trigger an RPA bot
        result_data = {{"case_id": case_id, "status": "processed"}}

        # ── Step 3: Post-processing / notifications ──────────────────────────
        logger.info("Automation complete for case %s — result: %s", case_id, result_data)
        return TaskResult(success=True, message="Automation completed successfully", case_id=case_id)

    except Exception as exc:
        logger.error("Automation failed for case %s: %s", case_id, exc)
        return TaskResult(success=False, message=str(exc), case_id=case_id)


if __name__ == "__main__":
    # Example execution
    test_result = automate_<snake_case_name>(case_id="CASE-001")
    print(test_result)
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Repeat the block above for all 3 steps. Customise EVERY script so each one reflects the
actual logic for that specific activity — do not produce three identical scripts.
Use realistic variable names, meaningful comments, and proper error handling throughout.
"""

# ─────────────────────────────────────────────
# CALL OLLAMA
# ─────────────────────────────────────────────

print_section("CALLING OLLAMA (llama3)")
print("  This may take 30–120 seconds depending on your hardware...\n")

try:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "system": (
                "You are a precise workflow automation engineer. "
                "You output structured automation reports with real Python code. "
                "You never give generic advice. Every response must match the exact format requested. "
                "Scripts must be functional, well-commented, and specific to the activity described."
            ),
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.15,   # low = more deterministic, structured output
                "top_p": 0.9,
                "repeat_penalty": 1.15  # reduces repetitive boilerplate
            }
        },
        timeout=180  # generous timeout for longer, richer responses
    )

except requests.exceptions.ConnectionError:
    print("  ✗  Could not connect to Ollama.")
    print("     Make sure Ollama is running:  ollama serve")
    print("     And the model is pulled:      ollama pull llama3")
    exit(1)

except requests.exceptions.Timeout:
    print("  ✗  Ollama timed out after 180 s.")
    print("     Try a smaller model (e.g. llama3:8b) or increase timeout.")
    exit(1)

# ─────────────────────────────────────────────
# PARSE & VALIDATE RESPONSE
# ─────────────────────────────────────────────

if response.status_code != 200:
    print(f"  ✗  Ollama returned HTTP {response.status_code}")
    print(f"     Response: {response.text[:500]}")
    exit(1)

try:
    raw = response.json()
except json.JSONDecodeError:
    print("  ✗  Ollama response was not valid JSON")
    exit(1)

result = raw.get("response", "").strip()

if not result:
    print("  ✗  Ollama returned an empty response")
    print("     Check: ollama run llama3  to verify the model works interactively")
    exit(1)

# Basic quality check — ensure at least 2 STEP blocks were returned
step_count = result.count("STEP:")
if step_count < 2:
    print(f"  ⚠  Warning: only {step_count} STEP block(s) found in response.")
    print("     The model may not have followed the format. Output saved anyway.\n")
else:
    print(f"  ✓  Received {step_count} automation step(s) from model")

# ─────────────────────────────────────────────
# DISPLAY OUTPUT
# ─────────────────────────────────────────────

print_section("AUTOMATION ANALYSIS OUTPUT")
print(result)

# ─────────────────────────────────────────────
# SAVE OUTPUT
# ─────────────────────────────────────────────

output_path = "ai_automation_output.txt"

header = f"""# ══════════════════════════════════════════════════════════════════
# AI Workflow Automation Report
# ══════════════════════════════════════════════════════════════════
# Generated by  : ollama_insights.py
# Model         : llama3 (via Ollama)
# Cases analysed: {total}
# Avg duration  : {avg:.2f} h  |  P90: {p90:.2f} h  |  Max: {maxd:.2f} h
# Bottlenecks   : {bottleneck_cases} cases above P90 ({100*bottleneck_cases/total:.1f}%)
# ══════════════════════════════════════════════════════════════════

"""

with open(output_path, "w", encoding="utf-8") as f:
    f.write(header)
    f.write(result)
    f.write("\n")

print_section("DONE")
print(f"  ✓  Report saved to  {output_path}")
print(f"  ✓  Reload the Streamlit dashboard to see the generated scripts")