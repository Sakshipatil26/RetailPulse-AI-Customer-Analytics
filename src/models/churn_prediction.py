import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
from xgboost import XGBClassifier
import matplotlib.pyplot as plt

def churn_prediction():
    print("🚀 Running churn prediction...")

    df = pd.read_csv("data/processed/labeled_customers.csv")

    # -------------------------------
    # CREATE CHURN LABEL (SIMULATION)
    # -------------------------------
    df['Churn'] = (
    (df['Recency'] > 180) &
    ((df['Frequency'] < 5) | (df['Monetary'] < 500))).astype(int)

    print("\nChurn Distribution:")
    print(df['Churn'].value_counts())

    # -------------------------------
    # FEATURES
    # -------------------------------
    X = df[['Recency','Frequency','Monetary']]
    y = df['Churn']

    # -------------------------------
    # SPLIT
    # -------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # -------------------------------
    # MODEL
    # -------------------------------
    model = XGBClassifier(scale_pos_weight=3)
    model.fit(X_train, y_train)

    # -------------------------------
    # PREDICTION
    # -------------------------------
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:,1]

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    print("ROC-AUC Score:", roc_auc_score(y_test, y_prob))

    # -------------------------------
    # FEATURE IMPORTANCE
    # -------------------------------
    importance = model.feature_importances_

    plt.figure(figsize=(8,5))

    bars = plt.bar(X.columns, importance)

    plt.title("Customer Churn Feature Importance")
    plt.xlabel("Features")
    plt.ylabel("Importance")

    # Add values on top of bars
    for bar in bars:
      yval = bar.get_height()
      plt.text(
        bar.get_x() + bar.get_width() / 2,
        yval,
        f"{yval:.2f}",
        ha='center',
        va='bottom'
    )

    plt.savefig("reports/churn_feature_importance.png")
    plt.show()

    # -------------------------------
    # SAVE
    # -------------------------------
    df['Churn_Prob'] = model.predict_proba(X)[:,1]

    df.to_csv("data/processed/churn_predictions.csv", index=False)

    print("✅ Churn predictions saved!")

if __name__ == "__main__":
    churn_prediction()