from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os

# ----------------------------
# Default DAG arguments
# ----------------------------
default_args = {
    "owner": "retailpulse",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

# ----------------------------
# Helper function to run scripts
# ----------------------------
def run_script(script_path):
    """
    Executes a python script safely inside Airflow task
    """
    exit_code = os.system(f"python {script_path}")

    if exit_code != 0:
        raise Exception(f"Failed: {script_path}")

# ----------------------------
# DAG Definition
# ----------------------------
with DAG(
    dag_id="retailpulse_ml_pipeline",
    default_args=default_args,
    description="End-to-end RetailPulse ML Pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,   # change to "@daily" if needed
    catchup=False,
    tags=["ml", "retail", "pipeline"]
) as dag:

    # ----------------------------
    # Tasks
    # ----------------------------

    clean_data = PythonOperator(
        task_id="clean_data",
        python_callable=run_script,
        op_args=["src/data_processing/clean_data.py"]
    )

    feature_engineering = PythonOperator(
        task_id="feature_engineering",
        python_callable=run_script,
        op_args=["src/features/build_features.py"]
    )

    segmentation = PythonOperator(
        task_id="segmentation",
        python_callable=run_script,
        op_args=["src/models/segmentation.py"]
    )

    label_customers = PythonOperator(
        task_id="label_customers",
        python_callable=run_script,
        op_args=["src/models/label_customers.py"]
    )

    model_evaluation = PythonOperator(
        task_id="model_evaluation",
        python_callable=run_script,
        op_args=["src/models/evaluate_model.py"]
    )

    time_series = PythonOperator(
        task_id="time_series",
        python_callable=run_script,
        op_args=["src/data_processing/time_series.py"]
    )

    prophet_forecast = PythonOperator(
        task_id="prophet_forecast",
        python_callable=run_script,
        op_args=["src/models/forecast_prophet.py"]
    )

    lstm_model = PythonOperator(
        task_id="lstm_model",
        python_callable=run_script,
        op_args=["src/models/lstm_model.py"]
    )

    hybrid_forecast = PythonOperator(
        task_id="hybrid_forecast",
        python_callable=run_script,
        op_args=["src/models/hybrid_forecast.py"]
    )

    churn_prediction = PythonOperator(
        task_id="churn_prediction",
        python_callable=run_script,
        op_args=["src/models/churn_prediction.py"]
    )

    inventory_optimization = PythonOperator(
        task_id="inventory_optimization",
        python_callable=run_script,
        op_args=["src/models/inventory_optimization.py"]
    )

    # ----------------------------
    # Dependencies (DAG Flow)
    # ----------------------------

    clean_data >> feature_engineering >> segmentation >> label_customers >> model_evaluation

    model_evaluation >> time_series >> prophet_forecast >> lstm_model >> hybrid_forecast

    hybrid_forecast >> churn_prediction >> inventory_optimization