# AI Workflow Transformer

An AI-powered workflow discovery and optimization platform designed to analyze enterprise operational data and generate actionable insights for process improvement.

## 🎯 Overview

**AI Workflow Transformer** transforms heterogeneous workflow signals from sources like GitHub issues, Jira tickets, and system logs into structured event logs. It applies process mining techniques to discover execution patterns, identifies performance bottlenecks, and generates optimization recommendations using local Large Language Models (LLMs).

The platform emphasizes **data privacy** and **enterprise readiness** through on-premise or hybrid deployment architecture.

## ✨ Key Features

- **Unified Data Ingestion**: Connect to GitHub, Jira, and enterprise logs
- **Process Mining**: Discover workflow patterns and execution paths
- **Performance Analytics**: Identify bottlenecks and transition delays
- **AI-Powered Insights**: Local LLM-based optimization recommendations
- **Interactive Dashboard**: Streamlit-based visualization of workflows and metrics
- **Enterprise Privacy**: All processing executed locally, no external data transmission

## 🏗️ Architecture

### High-Level Overview

The system comprises four major layers:

1. **Data Ingestion Layer**: Collect and normalize workflow data
2. **Process Mining & Analytics Layer**: Discover patterns and calculate metrics
3. **AI Insight Generation Layer**: Generate optimization recommendations using Ollama
4. **Visualization Layer**: Display results via Streamlit dashboard

```mermaid
graph LR
    SRC["📊 Enterprise Data Sources"]
    ING["📥 Data Ingestion API"]
    PREP["🧹 Log Preparation"]
    PM["⛏️ Process Mining Engine"]
    ANA["📈 Analytics Engine"]
    LLM["🤖 Local LLM - Ollama"]
    INS["💡 Insight Generator"]
    DASH["📱 Streamlit Dashboard"]
    DB[("💾 Workflow Storage")]

    SRC --> ING
    ING --> PREP
    PREP --> DB
    PREP --> PM
    PM --> ANA
    ANA --> LLM
    LLM --> INS
    INS --> DASH
    DB --> DASH
```

## 📦 Tech Stack

### Backend
- **Python 3.8+**
- **PM4PY**: Process mining library
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **FastAPI** (optional): REST API

### AI Layer
- **Ollama**: Local LLM inference engine
- **Llama 3** or compatible models

### Visualization
- **Streamlit**: Interactive dashboard
- **Plotly**: Advanced charting

### Data Storage
- **CSV-based workflow storage**: Rapid experimentation and portability

## 📥 Installation

### Prerequisites

- Python 3.8 or higher
- Ollama (for local LLM inference)
- pip or conda

### Setup Steps

1. **Clone or extract the project**
   ```bash
   cd AI-Workflow-Transformer
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Ollama is running**
   ```bash
   ollama serve llama2
   ```

5. **Launch the dashboard**
   ```bash
   streamlit run app.py
   ```

The dashboard will be available at `http://localhost:8501`

## 🚀 Quick Start

### Running the Full Pipeline

```bash
python run_pipeline.py
```

This orchestrates the complete workflow:
1. Fetches and validates data
2. Prepares event logs
3. Discovers workflow patterns
4. Calculates performance metrics
5. Generates AI insights
6. Stores results

### Individual Components

**Fetch and prepare data:**
```bash
python fetch_data.py
python prepare_log.py
```

**Discover workflows:**
```bash
python discover_workflow.py
```

**Analyze performance:**
```bash
python analysis.py
```

**Generate AI insights:**
```bash
python insight_generator.py
```

**View dashboard:**
```bash
python app.py
```

## 📁 Project Structure

```
AI-Workflow-Transformer/
├── fetch_data.py              # Data ingestion from GitHub, Jira, logs
├── prepare_log.py             # Log cleaning and normalization
├── discover_workflow.py       # Process mining and workflow discovery
├── analysis.py                # Performance and bottleneck analysis
├── ollama_insights.py         # Local LLM interface
├── insight_generator.py       # AI recommendation generation
├── task_classifier.py         # Task classification utilities
├── ai_task_classifier.py      # AI-based task classification
├── app.py                     # Streamlit dashboard
├── run_pipeline.py            # Complete pipeline orchestration
│
├── event_log.csv              # Raw workflow events
├── prepared_log.csv           # Cleaned event log
├── case_durations.csv         # Workflow durations
├── transition_delays.csv      # Transition timing analysis
├── task_classification.csv    # Task classifications
│
└── README.md                  # This file
```

## 🔄 Data Flow

```mermaid
sequenceDiagram
    participant User
    participant Dashboard
    participant API
    participant Processor
    participant Mining
    participant LLM
    participant Storage

    User->>Dashboard: Upload workflow source
    Dashboard->>API: Start analysis
    API->>Processor: Fetch & Validate Data
    Processor->>Storage: Store Event Logs
    Processor->>Mining: Discover Workflow
    Mining->>Processor: Workflow Graph
    Processor->>LLM: Send Metrics
    LLM->>Processor: Optimization Insights
    Processor->>Storage: Store Results
    API->>Dashboard: Visualization + Insights
    Dashboard->>User: Display Results
```

## 📊 Data Schema

### Event Log Structure
```
case_id        | activity      | timestamp           | resource
workflow_001   | create_issue  | 2024-01-15 10:30:00 | john_dev
workflow_001   | review       | 2024-01-15 11:00:00 | jane_eng
workflow_001   | deploy       | 2024-01-15 14:30:00 | ops_team
```

### Metrics Output
```
case_id        | duration (hours) | transition_delays
workflow_001   | 4.0              | [0.5, 3.5]
workflow_002   | 2.5              | [0.3, 2.2]
```

## 🤖 AI Insight Generation

The system uses **Ollama** for local LLM inference to:

- **Interpret inefficiencies**: Understand why workflows take longer than expected
- **Recommend automation**: Identify manual steps that could be automated
- **Suggest optimizations**: Propose process improvements based on patterns
- **Provide explanations**: Explain reasoning behind recommendations

### Advantages

✅ **Data Privacy**: All processing stays on-premise  
✅ **No External Dependencies**: Works without cloud APIs  
✅ **Cost-Effective**: No per-inference charges  
✅ **Enterprise-Ready**: Suitable for sensitive data  

## ⚡ Performance Characteristics

| Component | Time | Notes |
|-----------|------|-------|
| Data Ingestion | <5s | Depends on source size |
| Process Discovery | 5–20s | PM4PY algorithm complexity |
| AI Insight Generation | 3–10s | LLM inference time |
| Dashboard Rendering | <2s | Streamlit optimization |

## 🔐 Security & Privacy

- **Local Execution**: All data processing occurs on-premise
- **No External Transmission**: Zero data sent to external services
- **Enterprise Compliance**: Suitable for regulated industries
- **Secure Token Handling**: API credentials managed securely

## 🌐 Deployment

### Local Development
1. Install dependencies
2. Start Ollama service
3. Run pipeline
4. Launch dashboard

### Enterprise Deployment
- Deploy on on-premise servers or private cloud
- Optional GPU acceleration for LLM inference
- Internal network dashboard access
- Role-based access control (future enhancement)

## 📈 Use Cases

### 1. GitHub Workflow Analysis
Analyze issue → PR review → merge workflows to identify review bottlenecks.

### 2. Jira Process Optimization
Discover patterns in ticket lifecycle and optimize handoffs.

### 3. System Log Analysis
Extract workflow traces from logs to identify failure patterns.

### 4. Performance Monitoring
Continuously track workflow execution and detect degradation.

## 🔮 Future Enhancements

### Advanced Analytics
- Predictive workflow optimization
- Decision tree mining
- Process conformance checking

### Platform Expansion
- Multi-repository analysis
- Real-time monitoring
- Automation script generation

### Integrations
- Azure DevOps
- SAP workflows
- Enterprise ticketing systems
- Slack notifications

## 🛠️ Configuration

### Ollama Setup
```bash
# Install Ollama from https://ollama.ai

# Pull a model
ollama pull llama2

# Run service
ollama serve
```

### Environment Variables (Optional)
```bash
OLLAMA_HOST=localhost:11434
LOG_LEVEL=INFO
```

## 📝 Example Usage

### Analyze a GitHub Repository
```python
from fetch_data import fetch_github_workflow
from discover_workflow import discover_process
from analysis import analyze_performance

# Fetch data
events = fetch_github_workflow("owner/repo")

# Discover workflow
workflow_graph = discover_process(events)

# Analyze performance
metrics = analyze_performance(events)
```

### Generate Insights
```python
from insight_generator import generate_insights

recommendations = generate_insights(
    metrics=metrics,
    workflow_graph=workflow_graph
)
```


## 🎓 Key Concepts

### Event Log
Structured records of workflow activities with timestamps and resources.

### Process Mining
Algorithms that discover workflow patterns from execution data.

### Bottleneck
Activities or transitions that significantly delay workflow completion.

### Transition Delay
Time elapsed between consecutive workflow activities.

### Case Duration
Total time from workflow start to completion.

---

