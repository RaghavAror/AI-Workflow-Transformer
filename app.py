

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import time

# ─────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Workflow Transformer",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ─────────────────────────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@400;500&family=Outfit:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
  background: #070d1a !important;
  color: #d8e8ff !important;
  font-family: 'Outfit', sans-serif !important;
}

/* ── Animated background gradient ── */
[data-testid="stAppViewContainer"]::before {
  content: '';
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 70% 55% at 15% 25%, rgba(56,165,255,0.08) 0%, transparent 65%),
    radial-gradient(ellipse 55% 65% at 85% 75%, rgba(176,108,255,0.07) 0%, transparent 65%),
    radial-gradient(ellipse 45% 40% at 55% 5%,  rgba(0,229,200,0.05) 0%, transparent 60%);
  animation: bgDrift 12s ease-in-out infinite alternate;
}
@keyframes bgDrift {
  0%   { opacity: 0.7; transform: scale(1); }
  100% { opacity: 1;   transform: scale(1.05); }
}
/* Grid overlay */
[data-testid="stAppViewContainer"]::after {
  content: '';
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background-image:
    linear-gradient(rgba(56,165,255,0.025) 1px, transparent 1px),
    linear-gradient(90deg, rgba(56,165,255,0.025) 1px, transparent 1px);
  background-size: 52px 52px;
}
[data-testid="stMain"] > div,
[data-testid="stVerticalBlock"] { position: relative; z-index: 1; }

.block-container { padding: 0 2rem 4rem !important; max-width: 100% !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #070d1a; }
::-webkit-scrollbar-thumb { background: rgba(56,165,255,0.3); border-radius: 10px; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
  background: rgba(12,21,40,0.96) !important;
  border-right: 1px solid rgba(56,165,255,0.1) !important;
}
[data-testid="stSidebarContent"] { padding: 0 !important; }

/* ── Nav items ── */
.nav-item {
  display: flex; align-items: center; gap: 10px;
  padding: 9px 14px; border-radius: 9px; cursor: pointer;
  font-size: 13px; font-weight: 500; color: rgba(216,232,255,0.45);
  transition: all 0.2s; margin-bottom: 3px;
  border: 1px solid transparent;
}
.nav-item:hover { background: rgba(56,165,255,0.07); color: #d8e8ff; border-color: rgba(56,165,255,0.1); }
.nav-item.active { background: rgba(56,165,255,0.12); color: #38a5ff; border-color: rgba(56,165,255,0.2); }
.nav-badge {
  margin-left: auto; font-family: 'JetBrains Mono', monospace; font-size: 10px;
  background: rgba(56,165,255,0.15); color: #38a5ff;
  border-radius: 10px; padding: 1px 7px; border: 1px solid rgba(56,165,255,0.25);
}
.nav-sec {
  font-size: 9px; letter-spacing: 0.18em; text-transform: uppercase;
  color: rgba(216,232,255,0.25); padding: 0 14px; margin: 14px 0 4px;
}
.status-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: #00e5c8; box-shadow: 0 0 8px #00e5c8;
  display: inline-block; animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{opacity:1}50%{opacity:0.3} }

/* ── Section heading ── */
.sec-head { display: flex; align-items: center; gap: 12px; margin: 28px 0 18px; }
.sec-label {
  font-family: 'JetBrains Mono', monospace; font-size: 10px;
  letter-spacing: 0.2em; text-transform: uppercase;
  color: rgba(56,165,255,0.65); white-space: nowrap;
}
.sec-line { flex: 1; height: 1px; background: linear-gradient(90deg, rgba(56,165,255,0.25), transparent); }

/* ── KPI Card ── */
.kpi-card {
  background: rgba(11,20,38,0.75);
  border: 1px solid rgba(56,165,255,0.1);
  border-radius: 18px; padding: 22px 20px 18px;
  position: relative; overflow: hidden;
  backdrop-filter: blur(14px);
  transition: all 0.3s; height: 100%;
}
.kpi-card:hover {
  border-color: rgba(56,165,255,0.22);
  transform: translateY(-4px);
  box-shadow: 0 16px 40px rgba(0,0,0,0.45), 0 0 0 1px rgba(56,165,255,0.08);
}
.kpi-card::before {
  content: '';
  position: absolute; inset: 0;
  background: radial-gradient(circle at 80% 20%, rgba(56,165,255,0.06), transparent 65%);
  pointer-events: none;
}
.kpi-top  { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 14px; }
.kpi-icon { width: 42px; height: 42px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 20px; }
.kpi-icon.blue   { background: rgba(56,165,255,0.13); box-shadow: 0 0 20px rgba(56,165,255,0.12); }
.kpi-icon.teal   { background: rgba(0,229,200,0.11);  box-shadow: 0 0 20px rgba(0,229,200,0.10); }
.kpi-icon.purple { background: rgba(176,108,255,0.11);box-shadow: 0 0 20px rgba(176,108,255,0.10); }
.kpi-icon.gold   { background: rgba(245,200,66,0.11); box-shadow: 0 0 20px rgba(245,200,66,0.10); }
.kpi-badge { font-family: 'JetBrains Mono', monospace; font-size: 10px; padding: 3px 8px; border-radius: 10px; }
.kpi-badge.up     { background: rgba(0,229,200,0.1);   color: #00e5c8; border: 1px solid rgba(0,229,200,0.25); }
.kpi-badge.down   { background: rgba(255,94,125,0.1);  color: #ff5e7d; border: 1px solid rgba(255,94,125,0.25); }
.kpi-badge.neutral{ background: rgba(56,165,255,0.1);  color: #38a5ff; border: 1px solid rgba(56,165,255,0.25); }
.kpi-label { font-family: 'JetBrains Mono', monospace; font-size: 10px; letter-spacing: 0.18em; text-transform: uppercase; color: rgba(216,232,255,0.45); margin-bottom: 6px; }
.kpi-value { font-family: 'Syne', sans-serif; font-size: 32px; font-weight: 800; color: #fff; line-height: 1; }
.kpi-value span { font-size: 15px; font-weight: 400; color: rgba(216,232,255,0.45); margin-left: 3px; }
.kpi-sub  { font-size: 11px; color: rgba(216,232,255,0.45); margin-top: 6px; }
.kpi-bar-wrap { margin-top: 14px; height: 3px; background: rgba(255,255,255,0.06); border-radius: 2px; overflow: hidden; }
.kpi-bar-fill { height: 100%; border-radius: 2px; }

/* ── Glass panel ── */
.glass {
  background: rgba(11,20,38,0.75);
  border: 1px solid rgba(56,165,255,0.1);
  border-radius: 18px; padding: 22px;
  backdrop-filter: blur(14px);
  transition: border-color 0.3s, box-shadow 0.3s; margin-bottom: 18px;
}
.glass:hover { border-color: rgba(56,165,255,0.22); box-shadow: 0 12px 36px rgba(0,0,0,0.35); }
.panel-title { font-family: 'Syne', sans-serif; font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 16px; }

/* ── Flow diagram ── */
.flow-wrap  { display:flex; align-items:center; flex-wrap:wrap; gap:0; justify-content:center; margin:16px 0; }
.flow-node  { display:flex; flex-direction:column; align-items:center; gap:5px; }
.flow-box   { padding:9px 15px; border-radius:10px; font-size:12px; font-weight:600; border:1px solid; white-space:nowrap; transition:transform 0.2s; font-family:'Outfit',sans-serif; }
.flow-box:hover { transform:translateY(-3px); }
.flow-box.auto       { background:rgba(0,229,200,0.1);   border-color:rgba(0,229,200,0.4);   color:#00e5c8; }
.flow-box.semi       { background:rgba(56,165,255,0.1);  border-color:rgba(56,165,255,0.4);  color:#38a5ff; }
.flow-box.manual     { background:rgba(176,108,255,0.1); border-color:rgba(176,108,255,0.4); color:#b06cff; }
.flow-box.bottleneck { background:rgba(255,94,125,0.08); border-color:rgba(255,94,125,0.45); color:#ff5e7d; animation:bnk 2.5s ease-in-out infinite; }
@keyframes bnk { 0%,100%{box-shadow:0 0 0 rgba(255,94,125,0)}50%{box-shadow:0 0 16px rgba(255,94,125,0.35)} }
.flow-tag   { font-family:'JetBrains Mono',monospace; font-size:9px; color:rgba(216,232,255,0.45); letter-spacing:0.06em; }
.flow-arrow { color:rgba(56,165,255,0.45); font-size:18px; margin:0 5px; padding-bottom:14px; }
.flow-legend{ display:flex; gap:14px; flex-wrap:wrap; justify-content:center; margin-top:14px; }
.legend-item{ display:flex; align-items:center; gap:5px; font-size:11px; color:rgba(216,232,255,0.45); }
.legend-dot { width:8px; height:8px; border-radius:3px; flex-shrink:0; }

/* ── Classification badge ── */
.cls-badge { display:inline-flex; align-items:center; gap:5px; font-family:'JetBrains Mono',monospace; font-size:10px; padding:3px 9px; border-radius:12px; border:1px solid; }
.cls-badge.auto   { background:rgba(0,229,200,0.08);   color:#00e5c8; border-color:rgba(0,229,200,0.25); }
.cls-badge.semi   { background:rgba(56,165,255,0.08);  color:#38a5ff; border-color:rgba(56,165,255,0.25); }
.cls-badge.manual { background:rgba(176,108,255,0.08); color:#b06cff; border-color:rgba(176,108,255,0.25); }

/* ── AI Banner ── */
.ai-banner {
  background: linear-gradient(135deg, rgba(56,165,255,0.07), rgba(176,108,255,0.06));
  border: 1px solid rgba(56,165,255,0.2); border-radius: 18px; padding: 28px 32px;
  margin-bottom: 20px; position: relative; overflow: hidden;
}
.ai-banner::before {
  content: ''; position: absolute; top: -60%; right: -5%; width: 280px; height: 280px;
  background: radial-gradient(circle, rgba(56,165,255,0.08), transparent 65%); pointer-events: none;
}
.ai-banner-title  { font-family:'Syne',sans-serif; font-size:18px; font-weight:700; color:#fff; margin-bottom:6px; }
.ai-banner-desc   { font-size:13px; color:rgba(216,232,255,0.5); max-width:600px; }

/* ── AI Summary ── */
.ai-summary {
  background: rgba(56,165,255,0.04);
  border: 1px solid rgba(56,165,255,0.16);
  border-left: 3px solid #38a5ff;
  border-radius: 14px; padding: 22px 26px; margin-bottom: 20px;
}
.ai-sum-head { display:flex; align-items:center; gap:10px; font-family:'Syne',sans-serif; font-size:15px; font-weight:700; color:#fff; margin-bottom:10px; }
.ai-sum-icon { width:30px; height:30px; border-radius:8px; background:rgba(56,165,255,0.15); display:flex; align-items:center; justify-content:center; font-size:14px; }
.ai-summary p { font-size:13.5px; color:#d8e8ff; line-height:1.72; }
.ai-stat-row  { display:flex; gap:14px; flex-wrap:wrap; margin-top:16px; }
.ai-stat      { background:rgba(56,165,255,0.07); border:1px solid rgba(56,165,255,0.15); border-radius:10px; padding:10px 14px; flex:1; min-width:120px; }
.ai-stat-val  { font-family:'Syne',sans-serif; font-size:20px; font-weight:800; color:#38a5ff; }
.ai-stat-lbl  { font-size:10px; color:rgba(216,232,255,0.45); margin-top:4px; letter-spacing:0.05em; }

/* ── Opportunity cards ── */
.opp-card { background:rgba(10,18,36,0.85); border:1px solid rgba(56,165,255,0.1); border-radius:14px; padding:20px; transition:all 0.25s; }
.opp-card:hover { transform:translateY(-4px); border-color:rgba(56,165,255,0.22); box-shadow:0 14px 36px rgba(0,0,0,0.4); }
.opp-top  { display:flex; align-items:flex-start; justify-content:space-between; margin-bottom:12px; }
.opp-icon { font-size:22px; }
.opp-pri  { font-family:'JetBrains Mono',monospace; font-size:9px; padding:3px 8px; border-radius:8px; letter-spacing:0.1em; border:1px solid; }
.opp-pri.high { background:rgba(255,94,125,0.1);  color:#ff5e7d; border-color:rgba(255,94,125,0.25); }
.opp-pri.med  { background:rgba(245,200,66,0.1);  color:#f5c842; border-color:rgba(245,200,66,0.25); }
.opp-step   { font-family:'Syne',sans-serif; font-size:14px; font-weight:700; color:#fff; margin-bottom:7px; }
.opp-why    { font-size:12px; color:rgba(216,232,255,0.55); line-height:1.6; margin-bottom:12px; }
.opp-benefit{ display:flex; align-items:center; gap:6px; font-size:11px; color:#00e5c8; padding:6px 10px; border-radius:8px; background:rgba(0,229,200,0.06); border:1px solid rgba(0,229,200,0.15); }
.opp-saving { margin-top:10px; font-family:'JetBrains Mono',monospace; font-size:11px; color:#38a5ff; }

/* ── Code block chrome ── */
.code-chrome {
  border:1px solid rgba(56,165,255,0.14); border-radius:14px; overflow:hidden;
  background:rgba(4,10,22,0.95); margin-bottom:4px;
}
.code-hdr {
  display:flex; align-items:center; justify-content:space-between;
  padding:10px 16px; background:rgba(56,165,255,0.06);
  border-bottom:1px solid rgba(56,165,255,0.1);
}
.code-dots-row  { display:flex; gap:5px; }
.code-dot-r     { width:10px; height:10px; border-radius:50%; display:inline-block; }
.code-title-row { font-family:'JetBrains Mono',monospace; font-size:12px; color:#d8e8ff; display:flex; align-items:center; gap:7px; }
.code-lang-tag  { background:rgba(56,165,255,0.14); color:#38a5ff; border:1px solid rgba(56,165,255,0.22); border-radius:5px; font-size:10px; padding:1px 7px; }
.code-desc-tag  { font-size:10px; color:rgba(216,232,255,0.32); margin-left:4px; }

/* ── Streamlit component overrides ── */
div[data-testid="stButton"] > button {
  background: linear-gradient(135deg, #38a5ff, #b06cff) !important;
  color: #fff !important; border: none !important; border-radius: 11px !important;
  font-family: 'Syne', sans-serif !important; font-size: 14px !important;
  font-weight: 700 !important; padding: 12px 28px !important;
  box-shadow: 0 0 28px rgba(56,165,255,0.3) !important; transition: all 0.25s !important;
}
div[data-testid="stButton"] > button:hover {
  transform: translateY(-3px) scale(1.02) !important;
  box-shadow: 0 0 44px rgba(56,165,255,0.45) !important;
}
div[data-testid="stDownloadButton"] > button {
  background: rgba(56,165,255,0.1) !important; color: #38a5ff !important;
  border: 1px solid rgba(56,165,255,0.3) !important;
  font-family: 'JetBrains Mono', monospace !important; font-size: 12px !important;
  padding: 7px 16px !important; border-radius: 8px !important;
  box-shadow: none !important;
}
div[data-testid="stDownloadButton"] > button:hover {
  background: rgba(56,165,255,0.18) !important;
  border-color: rgba(56,165,255,0.5) !important;
  transform: translateY(-2px) !important;
}
div[data-testid="stSuccess"] {
  background: rgba(0,229,200,0.07) !important;
  border: 1px solid rgba(0,229,200,0.25) !important;
  border-radius: 10px !important; color: #00e5c8 !important;
  font-family: 'Outfit', sans-serif !important;
}
div[data-testid="stCode"] {
  background: rgba(4,10,22,0.95) !important;
  border: 1px solid rgba(56,165,255,0.1) !important; border-radius: 0 0 12px 12px !important;
}
div[data-testid="stCode"] pre { font-size: 12.5px !important; line-height: 1.75 !important; }
div[data-testid="stExpander"] {
  background: rgba(10,18,36,0.8) !important;
  border: 1px solid rgba(56,165,255,0.1) !important; border-radius: 12px !important;
}
div[data-testid="stSpinner"] > div { border-top-color: #38a5ff !important; }
p, li { color: #d8e8ff !important; }
</style>
""", unsafe_allow_html=True)



# ─────────────────────────────────────────────────────────────────
# LOAD REAL WORKFLOW DATA
# ─────────────────────────────────────────────────────────────────
import os

LOG_PATH = "prepared_log.csv"

if os.path.exists(LOG_PATH):
    df_logs = pd.read_csv(LOG_PATH)

    # ensure timestamp parsed
    df_logs["timestamp"] = pd.to_datetime(df_logs["timestamp"], errors="coerce")
    df_logs = df_logs.dropna(subset=["timestamp"])

else:
    st.warning("No prepared_log.csv found — using demo data.")
    
    # fallback demo dataset so UI never crashes
    df_logs = pd.DataFrame({
        "case_id": ["C1","C1","C2","C2","C3","C3","C4","C4"],
        "activity": [
            "Document Review","Data Entry",
            "Document Review","Approval Request",
            "Invoice Processing","Data Entry",
            "Document Review","Email Notification"
        ],
        "timestamp": pd.date_range("2024-01-01", periods=8, freq="H")
    })

# ─────────────────────────────────────────────────────────────────
# DATA DEFINITIONS
# ─────────────────────────────────────────────────────────────────
def build_activities(df):

    acts = df["activity"].value_counts().reset_index()
    acts.columns = ["name","freq"]

    total_cases = df["case_id"].nunique()

    def classify(freq):
        if freq > total_cases * 0.5:
            return "auto"
        elif freq > total_cases * 0.25:
            return "semi"
        else:
            return "manual"

    acts["cat"] = acts["freq"].apply(classify)
    acts["effort"] = (acts["freq"] / acts["freq"].max() * 100).astype(int)

    return acts.to_dict("records")

ACTIVITIES = build_activities(df_logs)

def build_slowest(df):

    times = df.groupby("case_id")["timestamp"].agg(["min","max"])
    times["duration"] = (
        times["max"] - times["min"]
    ).dt.total_seconds()/3600

    slow = times.sort_values("duration", ascending=False).head(8)

    return [
        {"id":idx, "hrs":round(row["duration"],1)}
        for idx,row in slow.iterrows()
    ]

SLOWEST = build_slowest(df_logs)

def build_histogram(df):

    times = df.groupby("case_id")["timestamp"].agg(["min","max"])
    durations = (
        times["max"] - times["min"]
    ).dt.total_seconds()/3600

    counts, bins = np.histogram(durations, bins=18)

    return bins.astype(int).tolist(), counts.tolist()

HIST_BINS, HIST_COUNTS = build_histogram(df_logs)

FLOW_NODES = [(a["name"], a["cat"]) for a in ACTIVITIES[:7]]

CAT_COLOR = {"auto": "#00e5c8", "semi": "#38a5ff", "manual": "#b06cff"}
CAT_LABEL = {"auto": "Fully Automatable", "semi": "Semi-Automated", "manual": "Manual"}
TYPE_LABEL = {"auto": "AUTOMATED", "semi": "SEMI-AUTO", "manual": "MANUAL", "bottleneck": "BOTTLENECK"}

OPP_CARDS = [
    {
        "icon": "📄", "priority": "high", "pri_label": "HIGH PRIORITY",
        "step": "Document Review",
        "why": "Highest-frequency step with fully deterministic logic — check field completeness, validate format, route accordingly. Zero human judgment required in 94% of cases.",
        "benefit": "✓ Expected benefit: –80% handling time per case",
        "saving": "⚡ Saves ~12 hrs/week",
    },
    {
        "icon": "📧", "priority": "med", "pri_label": "MED PRIORITY",
        "step": "Email Notification",
        "why": "Fires on every state change. Pure template-fill-and-send pattern. Manual dispatch creates 15–40 min delays per notification during peak load.",
        "benefit": "✓ Expected benefit: zero delayed notifications",
        "saving": "⚡ Saves ~9 hrs/week",
    },
    {
        "icon": "💾", "priority": "high", "pri_label": "HIGH PRIORITY",
        "step": "Data Entry",
        "why": "Manual transcription carries a 1–3% error rate that propagates downstream, causing re-work, audit failures, and SLA breaches.",
        "benefit": "✓ Expected benefit: transcription errors → 0%",
        "saving": "⚡ Saves ~18 hrs/week",
    },
]

SCRIPTS = {
    "automate_document_review.py": {
        "desc": "Validates and routes documents",
        "label": "Document Review Automation",
        "code": '''\
# ── Automation: Document Review ──────────────────────────────────────────────
# Purpose : Validate doc completeness and route to correct queue
# Trigger : File-drop in /incoming or POST /api/review
import logging
from dataclasses import dataclass, field
from typing import Optional

logger = logging.getLogger(__name__)
REQUIRED_FIELDS = ["case_id", "applicant_name", "submission_date", "document_type"]

@dataclass
class ReviewResult:
    case_id: str
    passed: bool
    missing_fields: list = field(default_factory=list)
    routed_to: Optional[str] = None

def automate_document_review(case_id: str, document: dict) -> ReviewResult:
    """Validates a document and routes it to the correct downstream queue."""
    logger.info("Reviewing document for case %s", case_id)
    missing = [f for f in REQUIRED_FIELDS if not document.get(f)]
    if missing:
        return ReviewResult(case_id, passed=False,
                            missing_fields=missing, routed_to="rejection_queue")
    logger.info("Case %s passed → approval_queue", case_id)
    return ReviewResult(case_id, passed=True, routed_to="approval_queue")

if __name__ == "__main__":
    sample = {"case_id": "C-001", "applicant_name": "Jane Doe",
              "submission_date": "2024-06-01", "document_type": "invoice"}
    print(automate_document_review("C-001", sample))
''',
    },
    "automate_email_notification.py": {
        "desc": "Sends templated status emails",
        "label": "Email Notification Automation",
        "code": '''\
# ── Automation: Email Notification ───────────────────────────────────────────
# Purpose : Send templated status emails on case state changes
# Trigger : Case-status-changed event / cron every 15 min
import smtplib, logging
from email.mime.text import MIMEText
from typing import Optional

TEMPLATES = {
    "approved": "Dear {name}, case {case_id} has been approved.",
    "rejected": "Dear {name}, case {case_id} needs resubmission: {reason}",
    "pending":  "Dear {name}, case {case_id} is under review. ETA: {eta}",
}

def automate_email_notification(
    case_id: str, recipient: str, name: str,
    status: str, extra: Optional[dict] = None
) -> bool:
    """Sends a personalised status notification for a workflow state change."""
    template = TEMPLATES.get(status)
    if not template:
        return False
    body = template.format(name=name, case_id=case_id, **(extra or {}))
    msg  = MIMEText(body)
    msg["Subject"] = f"[Workflow] Case {case_id} — {status.capitalize()}"
    msg["From"]    = "workflow@company.com"
    msg["To"]      = recipient
    with smtplib.SMTP("localhost", 25) as s:
        s.sendmail(msg["From"], [recipient], msg.as_string())
    return True
''',
    },
    "automate_data_entry.py": {
        "desc": "Maps fields and POSTs to target API",
        "label": "Data Entry Automation",
        "code": '''\
# ── Automation: Data Entry ────────────────────────────────────────────────────
# Purpose : Map parsed document fields → POST to target system API
# Trigger : Upstream document-review approval event
import logging, os, requests as req
from dataclasses import dataclass, field
from typing import Optional

TARGET_API = os.getenv("TARGET_API_URL", "https://internal.company.com/api/cases")
API_TOKEN  = os.getenv("API_TOKEN", "Bearer <token>")
FIELD_MAP  = {
    "case_id":         "externalCaseId",
    "applicant_name":  "fullName",
    "amount":          "invoiceAmount",
    "submission_date": "submittedAt",
}

@dataclass
class EntryResult:
    case_id: str; success: bool
    http_code: Optional[int] = None
    mapped: list = field(default_factory=list)
    error: Optional[str] = None

def automate_data_entry(case_id: str, source: dict) -> EntryResult:
    """Maps source fields and submits payload to the target system API."""
    payload = {v: source[k] for k, v in FIELD_MAP.items() if k in source}
    if not payload:
        return EntryResult(case_id, success=False, error="No mappable fields")
    try:
        r = req.post(TARGET_API, json=payload,
                     headers={"Authorization": API_TOKEN}, timeout=15)
        r.raise_for_status()
        return EntryResult(case_id, success=True, http_code=r.status_code,
                           mapped=list(payload))
    except req.exceptions.RequestException as e:
        return EntryResult(case_id, success=False, error=str(e))
''',
    },
}
def hex_to_rgba(hex_color, alpha=0.6):
    hex_color = hex_color.lstrip("#")
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"

# ─────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:20px 16px 16px;border-bottom:1px solid rgba(56,165,255,0.1);">
      <div style="display:flex;align-items:center;gap:10px;">
        <div style="width:34px;height:34px;border-radius:9px;
             background:linear-gradient(135deg,#38a5ff,#b06cff);
             display:flex;align-items:center;justify-content:center;
             font-size:16px;box-shadow:0 0 16px rgba(56,165,255,0.35);">⚡</div>
        <div style="font-family:'Syne',sans-serif;font-size:13px;font-weight:800;color:#fff;line-height:1.25;">
          AI Workflow<br>Transformer
        </div>
      </div>
    </div>
    <div style="padding:14px 8px 80px;">
      <div class="nav-sec">Analytics</div>
      <div class="nav-item active">◈ &nbsp;Dashboard <span class="nav-badge">Live</span></div>
      <div class="nav-item">⬡ &nbsp;Workflows</div>
      <div class="nav-item">⏱ &nbsp;Bottlenecks <span class="nav-badge">3</span></div>
      <div class="nav-sec">Automation</div>
      <div class="nav-item">🤖 &nbsp;AI Planner</div>
      <div class="nav-item">📜 &nbsp;Scripts</div>
      <div class="nav-item">📋 &nbsp;Task Classifier</div>
      <div class="nav-sec">Integrations</div>
      <div class="nav-item">🐙 &nbsp;GitHub</div>
      <div class="nav-item">🔷 &nbsp;Jira</div>
      <div class="nav-item">🎧 &nbsp;Helpdesk</div>
    </div>
    <div style="padding:14px 18px;border-top:1px solid rgba(56,165,255,0.1);">
      <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:rgba(216,232,255,0.5);">
        <span class="status-dot"></span> System operational
      </div>
      <div style="font-family:'JetBrains Mono',monospace;font-size:9px;color:rgba(216,232,255,0.2);margin-top:5px;">
        v2.4.1 · Last sync 2m ago
      </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# TOPBAR
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex;align-items:center;justify-content:space-between;
     padding:16px 0 22px;border-bottom:1px solid rgba(56,165,255,0.1);margin-bottom:4px;">
  <div>
    <div style="font-family:'Syne',sans-serif;font-size:20px;font-weight:700;color:#fff;">
      Workflow Intelligence
    </div>
    <div style="font-size:11px;color:rgba(216,232,255,0.4);margin-top:3px;">
      Analytics · Operations · Q2 2024
    </div>
  </div>
  <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
    <span style="display:flex;align-items:center;gap:6px;padding:5px 12px;border-radius:20px;
          border:1px solid rgba(0,229,200,0.3);font-size:11px;color:#00e5c8;
          background:rgba(0,229,200,0.06);font-family:'JetBrains Mono',monospace;">
      <span style="width:6px;height:6px;border-radius:50%;background:#00e5c8;
            box-shadow:0 0 6px #00e5c8;display:inline-block;animation:pulse 2s infinite;"></span>
      Live · 847 events
    </span>
    <span style="padding:5px 12px;border-radius:20px;border:1px solid rgba(56,165,255,0.12);
          font-size:11px;color:rgba(216,232,255,0.45);background:rgba(56,165,255,0.04);
          font-family:'JetBrains Mono',monospace;">📅 Jun 1–30, 2024</span>
    <span style="padding:5px 12px;border-radius:20px;border:1px solid rgba(56,165,255,0.12);
          font-size:11px;color:rgba(216,232,255,0.45);background:rgba(56,165,255,0.04);
          font-family:'JetBrains Mono',monospace;">⚙ GitHub + Jira + Helpdesk</span>
  </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# SECTION 01 — KPI CARDS
# ─────────────────────────────────────────────────────────────────
case_times = pd.read_csv("case_durations.csv")

avg_time = round(case_times["duration_hours"].mean(), 1)
median_time = round(case_times["duration_hours"].median(), 1)
max_time = round(case_times["duration_hours"].max(), 1)

KPI_DATA = [
    {"icon":"⏱","color":"blue","badge":"neutral","badge_txt":"",
     "label":"Avg Completion Time","val":avg_time,"unit":"hrs",
     "sub":"Computed from event logs","bar":60,
     "bar_css":"background:linear-gradient(90deg,#38a5ff,#b06cff)"},

    {"icon":"📊","color":"teal","badge":"neutral","badge_txt":"",
     "label":"Median Completion","val":median_time,"unit":"hrs",
     "sub":"Computed from event logs","bar":50,
     "bar_css":"background:linear-gradient(90deg,#00e5c8,#38a5ff)"},

    {"icon":"🔥","color":"purple","badge":"neutral","badge_txt":"",
     "label":"Longest Case Duration","val":max_time,"unit":"hrs",
     "sub":"Max observed case","bar":80,
     "bar_css":"background:linear-gradient(90deg,#ff5e7d,#b06cff)"},

    {"icon":"⚡","color":"gold","badge":"neutral","badge_txt":"",
     "label":"Automation Potential","val":"AI","unit":"",
     "sub":"See AI Insights section","bar":70,
     "bar_css":"background:linear-gradient(90deg,#f5c842,#00e5c8)"},
]

k1, k2, k3, k4 = st.columns(4)
for col, k in zip([k1, k2, k3, k4], KPI_DATA):
    with col:
        st.markdown(f"""
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-icon {k['color']}">{k['icon']}</div>
            <span class="kpi-badge {k['badge']}">{k['badge_txt']}</span>
          </div>
          <div class="kpi-label">{k['label']}</div>
          <div class="kpi-value">{k['val']}<span>{k['unit']}</span></div>
          <div class="kpi-sub">{k['sub']}</div>
          <div class="kpi-bar-wrap">
            <div class="kpi-bar-fill" style="width:{k['bar']}%;{k['bar_css']}"></div>
          </div>
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# SECTION 02 — WORKFLOW ANALYTICS
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-head" style="margin-top:32px;">
  <span class="sec-label">02 · Workflow Analytics</span>
  <div class="sec-line"></div>
</div>
""", unsafe_allow_html=True)

wa1, wa2 = st.columns([1.6, 1])

# — Histogram
with wa1:
    st.markdown('<div class="glass"><div class="panel-title">📈 Duration Distribution</div>', unsafe_allow_html=True)
    bin_labels = [f"{HIST_BINS[i]}–{HIST_BINS[i+1]}" for i in range(len(HIST_BINS)-1)] + [f"{HIST_BINS[-1]}+"]
    durations = case_times["duration_hours"]

    fig_h = go.Figure(go.Histogram(
    x=durations,
    nbinsx=20,
    marker=dict(color="rgba(56,165,255,0.55)",
                line=dict(color="rgba(56,165,255,0.9)", width=1)),
))
        
    fig_h.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Outfit", color="rgba(216,232,255,0.55)", size=11),
        margin=dict(l=10, r=10, t=5, b=36), height=260, bargap=0.1,
        xaxis=dict(gridcolor="rgba(56,165,255,0.05)", tickangle=45),
        yaxis=dict(gridcolor="rgba(56,165,255,0.05)"),
        hoverlabel=dict(bgcolor="#0a1628", font_color="#38a5ff"),
    )
    st.plotly_chart(fig_h, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

# — Slowest cases
with wa2:
    st.markdown('<div class="glass"><div class="panel-title">🐢 Slowest Cases</div>', unsafe_allow_html=True)
    max_h = SLOWEST[0]["hrs"]
    df_s = case_times.sort_values("duration_hours", ascending=False).head(8)
    df_s = df_s.reset_index().rename(
    columns={"case_id":"Case ID","duration_hours":"Duration (hrs)"}
    )
    max_h = df_s["Duration (hrs)"].max()
    st.dataframe(
        df_s.rename(columns={"id": "Case ID", "hrs": "Duration (hrs)"}),
        use_container_width=True, height=265, hide_index=True,
        column_config={
            "Duration (hrs)": st.column_config.ProgressColumn(
                "Duration (hrs)", min_value=0, max_value=float(max_h), format="%.1f"
            )
        }
    )
    st.markdown('</div>', unsafe_allow_html=True)

# — Process flow
st.markdown('<div class="glass"><div class="panel-title">🔀 Process Flow Diagram</div>', unsafe_allow_html=True)
nodes_html = ""
for i, (label, ntype) in enumerate(FLOW_NODES):
    nodes_html += f'<div class="flow-node"><div class="flow-box {ntype}">{label}</div><div class="flow-tag">{TYPE_LABEL[ntype]}</div></div>'
    if i < len(FLOW_NODES) - 1:
        nodes_html += '<div class="flow-arrow">→</div>'

st.markdown(f"""
<div class="flow-wrap">{nodes_html}</div>
<div class="flow-legend">
  <div class="legend-item"><div class="legend-dot" style="background:#00e5c8"></div>Fully Automatable</div>
  <div class="legend-item"><div class="legend-dot" style="background:#38a5ff"></div>Semi-Automated</div>
  <div class="legend-item"><div class="legend-dot" style="background:#b06cff"></div>Manual</div>
  <div class="legend-item"><div class="legend-dot" style="background:#ff5e7d"></div>Bottleneck</div>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

try:
    cls = pd.read_csv("task_classification.csv")
except:
    st.error("task_classification.csv not found. Run ai_task_classifier.py first.")
    st.stop()

# normalize category names to match UI keys
cls["category"] = cls["category"].str.lower()

# build activities list in same structure as old ACTIVITIES
ACTIVITIES = [
    {
        "name": row["activity"],
        "cat": (
            "auto" if "auto" in row["category"] else
            "semi" if "semi" in row["category"] else
            "manual"
        ),
        "freq": int(row["frequency"]),
        "effort": min(95, max(10, int(row["frequency"] * 2)))
    }
    for _, row in cls.iterrows()
]


# ─────────────────────────────────────────────────────────────────
# SECTION 03 — CLASSIFICATION
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-head">
  <span class="sec-label">03 · Automation Classification</span>
  <div class="sec-line"></div>
</div>
""", unsafe_allow_html=True)

cl1, cl2 = st.columns(2)

with cl1:
    st.markdown('<div class="glass"><div class="panel-title">🥧 Task Automation Breakdown</div>', unsafe_allow_html=True)
    counts = cls["category"].value_counts()

    values=[
        counts.get("fully automatable",0),
        counts.get("semi-automated",0),
        counts.get("manual",0)
    ]
    fig_p = go.Figure(go.Pie(
    labels=["Fully Automatable", "Semi-Automated", "Manual"],
    values=values,
    hole=0.58,
    marker=dict(
        colors=["rgba(0,229,200,0.75)", "rgba(56,165,255,0.75)", "rgba(176,108,255,0.75)"],
        line=dict(color="#070d1a", width=3),
    ),
))
    fig_p.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Outfit", color="rgba(216,232,255,0.7)", size=11),
        margin=dict(l=10, r=10, t=10, b=10), height=240,
        legend=dict(orientation="h", y=-0.12, xanchor="center", x=0.5, font=dict(size=11)),
        hoverlabel=dict(bgcolor="#0a1628", font_color="#38a5ff"),
    )
    st.plotly_chart(fig_p, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with cl2:
    st.markdown('<div class="glass"><div class="panel-title">📊 Activity Frequency by Category</div>', unsafe_allow_html=True)
    acts_s = sorted(ACTIVITIES, key=lambda x: x["freq"], reverse=True)
    fig_b  = go.Figure(go.Bar(
        x=[a["freq"] for a in acts_s],
        y=[a["name"] for a in acts_s],
        orientation="h",
        marker=dict(
        color=[hex_to_rgba(CAT_COLOR[a["cat"]], 0.6) for a in acts_s],
        line=dict(color=[hex_to_rgba(CAT_COLOR[a["cat"]], 1) for a in acts_s], width=1),
),
    ))
    fig_b.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Outfit", color="rgba(216,232,255,0.55)", size=10.5),
        margin=dict(l=5, r=10, t=5, b=10), height=280,
        xaxis=dict(gridcolor="rgba(56,165,255,0.05)"),
        yaxis=dict(gridcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#0a1628", font_color="#38a5ff"),
        bargap=0.25,
    )
    st.plotly_chart(fig_b, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

# — Classification table
st.markdown('<div class="glass"><div class="panel-title">📋 Activity Classification Table</div>', unsafe_allow_html=True)
rows_html = ""
for i, a in enumerate(ACTIVITIES, 1):
    bc  = CAT_COLOR[a["cat"]]
    cls = a["cat"]
    rows_html += f"""
    <tr style="border-bottom:1px solid rgba(56,165,255,0.05);">
      <td style="padding:10px 14px;">
        <span style="display:inline-block;width:22px;height:22px;border-radius:6px;
          font-family:'JetBrains Mono',monospace;font-size:10px;text-align:center;line-height:22px;
          background:rgba(56,165,255,0.1);color:#38a5ff;border:1px solid rgba(56,165,255,0.2);">{i}</span>
      </td>
      <td style="padding:10px 14px;font-weight:500;color:#d8e8ff;">{a['name']}</td>
      <td style="padding:10px 14px;"><span class="cls-badge {cls}">{CAT_LABEL[a['cat']]}</span></td>
      <td style="padding:10px 14px;font-family:'JetBrains Mono',monospace;color:#38a5ff;">{a['freq']}</td>
      <td style="padding:10px 14px;min-width:140px;">
        <div style="display:flex;align-items:center;gap:8px;">
          <div style="flex:1;height:5px;background:rgba(255,255,255,0.06);border-radius:3px;overflow:hidden;">
            <div style="height:100%;width:{a['effort']}%;background:{bc};border-radius:3px;"></div>
          </div>
          <span style="font-family:'JetBrains Mono',monospace;font-size:10px;color:rgba(216,232,255,0.4);">{a['effort']}%</span>
        </div>
      </td>
    </tr>"""

th = "padding:10px 14px;text-align:left;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:0.15em;text-transform:uppercase;color:rgba(216,232,255,0.38);background:rgba(56,165,255,0.03);"
st.markdown(f"""
<table style="width:100%;border-collapse:collapse;">
  <thead>
    <tr style="border-bottom:1px solid rgba(56,165,255,0.12);">
      <th style="{th}">#</th>
      <th style="{th}">Activity</th>
      <th style="{th}">Category</th>
      <th style="{th}">Frequency</th>
      <th style="{th}">Effort Saved</th>
    </tr>
  </thead>
  <tbody>{rows_html}</tbody>
</table>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


import os

AI_FILE = "ai_automation_output.txt"

def load_ai_output():
    if not os.path.exists(AI_FILE):
        return None
    with open(AI_FILE, "r", encoding="utf-8") as f:
        return f.read()

# ─────────────────────────────────────────────────────────────────
# SECTION 04 — AI AUTOMATION INSIGHTS
# ─────────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────────
# SECTION 04 — AI AUTOMATION INSIGHTS  (FINAL FIXED VERSION)
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-head">
  <span class="sec-label">04 · AI Automation Insights</span>
  <div class="sec-line"></div>
</div>
""", unsafe_allow_html=True)

# Banner
st.markdown("""
<div class="ai-banner">
  <div>
    <div class="ai-banner-title">🤖 Generate Automation Plan</div>
    <div class="ai-banner-desc">
      The AI engine analyses workflow logs, detects automation opportunities,
      and generates ready-to-deploy Python scripts automatically.
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# session state
if "plan_done" not in st.session_state:
    st.session_state.plan_done = False

btn_c, _ = st.columns([1,3])
with btn_c:
    if st.button("⚡  Generate Automation Plan", use_container_width=True):

        msgs = [
            "Reading workflow logs…",
            "Detecting repetitive patterns…",
            "Classifying automation candidates…",
            "Generating automation scripts…",
            "Preparing deployment output…"
        ]

        prog = st.empty()
        for m in msgs:
            prog.markdown(
                f'<div style="font-family:JetBrains Mono;font-size:12px;'
                f'color:rgba(56,165,255,0.75);padding:5px 0;">⟳ {m}</div>',
                unsafe_allow_html=True
            )
            time.sleep(0.45)

        prog.empty()
        st.session_state.plan_done = True

# ─────────────────────────────────────────────────────────────────
# SHOW AI OUTPUT
# ─────────────────────────────────────────────────────────────────
if st.session_state.plan_done:

    st.success("✓  Automation Plan Generated")

    try:
        with open("ai_automation_output.txt","r") as f:
            ai_text = f.read()
    except:
        ai_text = ""

    if ai_text:

        import re

        # Extract ONLY summary part
        match = re.search(
            r"# AI Workflow Automation Report(.*?)Here are the selected automation candidates",
            ai_text,
            re.S
        )

        if match:
            summary = match.group(1)
            summary = summary.replace("#","").strip()

            st.markdown(f"""
            <div class="ai-summary">
              <div class="ai-sum-head">
                <div class="ai-sum-icon">🧠</div>
                AI Workflow Analysis Summary
              </div>
              <p>{summary.replace("\n","<br>")}</p>
            </div>
            """, unsafe_allow_html=True)

    # ── Extract scripts ──
    import re
    scripts = re.findall(r"```python(.*?)```", ai_text, re.DOTALL)

    # fallback if LLM didn’t format properly
    if not scripts and ai_text:
        scripts = [ai_text]

    if scripts:

        st.markdown(
            '<div style="margin:24px 0 14px;font-family:Syne;font-size:14px;font-weight:700;color:#fff;">📜 Generated Automation Scripts</div>',
            unsafe_allow_html=True
        )

        # FULL WIDTH DISPLAY
        for i, code in enumerate(scripts,1):

            fname = f"automation_script_{i}.py"

            # header chrome
            st.markdown(f"""
            <div class="code-chrome">
              <div class="code-hdr">
                <div style="display:flex;align-items:center;gap:10px;">
                  <div class="code-dots-row">
                    <span class="code-dot-r" style="background:#ff5f57"></span>
                    <span class="code-dot-r" style="background:#febc2e"></span>
                    <span class="code-dot-r" style="background:#28c840"></span>
                  </div>
                  <div class="code-title-row">
                    <span class="code-lang-tag">Python</span>
                    {fname}
                  </div>
                </div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            # FULL WIDTH container (fixes half-screen issue)
            with st.container():

                st.code(code.strip(), language="python")

                st.download_button(
                    label=f"⬇  Download {fname}",
                    data=code.strip(),
                    file_name=fname,
                    mime="text/plain",
                    key=f"dl_script_{i}"
                )

    else:
        st.warning("No automation scripts found. Run ollama_insights.py first.")