import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestRegressor
import pandas as pd

def run_mlflow():
    print("🚀 MLflow tracking started...")

    df = pd.read_csv("data/processed/rfm.csv")

    X = df[['Recency','Frequency','Monetary']]
    y = df['Monetary']

    with mlflow.start_run():

        model = RandomForestRegressor(n_estimators=100)
        model.fit(X, y)

        score = model.score(X, y)

        mlflow.log_param("n_estimators", 100)
        mlflow.log_metric("score", score)

        mlflow.sklearn.log_model(model, "model")

        print("✅ MLflow run completed")

if __name__ == "__main__":
    run_mlflow()