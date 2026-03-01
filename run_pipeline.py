import os
import subprocess
import sys

def run_step(name, command):
    print(f"\n===== Running: {name} =====")
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"❌ Step failed: {name}")
        sys.exit(1)
    print(f"✅ Completed: {name}")

print("\n🚀 AI Workflow Transformer Pipeline Starting...\n")

# 1️⃣ Fetch GitHub data
if not os.path.exists("event_log.csv"):
    run_step("Fetching GitHub data", "python3 fetch_data.py")
else:
    print("⚡ event_log.csv already exists, skipping fetch")

# 2️⃣ Prepare logs
run_step("Preparing log", "python3 prepare_log.py")

# 3️⃣ Discover workflow model
run_step("Process discovery", "python3 discover_workflow.py")

# 4️⃣ Run analysis + bottlenecks
run_step("Workflow analysis", "python3 analysis.py")

run_step("AI Task Classification", "python3 ai_task_classifier.py")

# 5️⃣ Run AI insights (Ollama)
print("\n⚠️ Make sure Ollama is running:  ollama serve")
run_step("AI Insights generation", "python3 ollama_insights.py")

# 6️⃣ Ask if user wants dashboard
choice = input("\nOpen dashboard now? (y/n): ").lower()
if choice == "y":
    print("\nLaunching Streamlit dashboard...")
    subprocess.run("python3 -m streamlit run app.py", shell=True)

print("\n🎉 Pipeline finished successfully!")