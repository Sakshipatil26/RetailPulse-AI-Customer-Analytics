"""
🚀 RetailPulse Pipeline

📌 What is DAG (Directed Acyclic Graph)?

A DAG is a workflow structure used in Apache Airflow where:
- Tasks are executed in a fixed order
- There are NO loops (A → B → C, but not A → B → A)

📊 Example DAG Flow in this Project:
Clean Data → Feature Engineering → Segmentation → Forecasting → Optimization

🔹 Key Concepts:
1. DAG → Defines workflow
2. Task → Individual step (like cleaning, training)
3. Operator → Executes task (PythonOperator, BashOperator)
4. Dependency → Defines order (task1 >> task2)
5. Scheduler → Runs tasks automatically (daily/hourly)


⚠️ Note:
We are NOT using Airflow here due to environment issues.
Instead, we simulate DAG execution using Python script.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def run_step(name, script):
    print(f"\n▶ {name}")
    result = os.system(f"python {script}")

    if result != 0:
        print(f"❌ Failed: {name}")
        exit(1)
    else:
        print(f"✅ {name} completed")

def run_pipeline():
    print("🚀 Starting RetailPulse ML Pipeline...\n")

    steps = [
        ("Clean Data", "src/data_processing/clean_data.py"),
        ("Feature Engineering", "src/features/build_features.py"),
        ("Customer Segmentation", "src/models/segmentation.py"),
        ("Label Customer", "src/models/label_customers.py"),
        ("Model Evaluation", "src/models/evaluate_model.py"),
        ("Optuna Hyperparameter Tuning", "src/models/optuna_tuning.py"),
        ("MLflow Experiment Tracking", "src/models/mlflow_tracking.py"),
        ("Time Series", "src/data_processing/time_series.py"),
        ("Prophet Forecast", "src/models/forecast_prophet.py"),
        ("LSTM Model", "src/models/lstm_model.py"),
        ("Hybrid Forecast", "src/models/hybrid_forecast.py"),
        ("Churn Prediction", "src/models/churn_prediction.py"),
        ("Inventory Optimization","src/models/inventory_optimization.py"),
        ("Data Drift Detection", "src/models/data_drift.py")
    ]

    for name, script in steps:
        run_step(name, script)

    print("\n🎉 PIPELINE COMPLETED SUCCESSFULLY!")

if __name__ == "__main__":
    run_pipeline()