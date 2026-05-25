import optuna
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score

def objective(trial):
    df = pd.read_csv("data/processed/rfm.csv")

    X = df[['Recency','Frequency','Monetary']]
    y = df['Monetary']

    n_estimators = trial.suggest_int("n_estimators", 50, 200)
    max_depth = trial.suggest_int("max_depth", 3, 10)

    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth
    )

    score = cross_val_score(model, X, y, cv=3).mean()

    return score

def run_optuna():
    print("🚀 Running Optuna tuning...")

    study = optuna.create_study(direction="maximize")
    study.optimize(objective, n_trials=20)

    print("Best Params:", study.best_params)
    print("Best Score:", study.best_value)

if __name__ == "__main__":
    run_optuna()