from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent


def load_forecast():
    df = pd.read_csv(BASE_DIR / "data/processed/forecast.csv")
    df["ds"] = pd.to_datetime(df["ds"])
    return df


def load_customers():
    return pd.read_csv(BASE_DIR / "data/processed/labeled_customers.csv")


def load_churn():
    return pd.read_csv(BASE_DIR / "data/processed/churn_predictions.csv")


def load_inventory():
    df = pd.read_csv(BASE_DIR / "data/processed/inventory_plan.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df