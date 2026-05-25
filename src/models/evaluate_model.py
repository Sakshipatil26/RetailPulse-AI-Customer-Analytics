import pandas as pd
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

def evaluate_clustering():
    print("🚀 Evaluating clustering model...")

    df = pd.read_csv("data/processed/segmented_customers.csv")

    print("Data Shape:", df.shape)

    # Features
    X = df[['Recency', 'Frequency', 'Monetary']]

    # 🔥 SCALE DATA (CRITICAL)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    labels = df['Cluster']

    score = silhouette_score(X_scaled, labels)

    print(f"\n📊 Silhouette Score: {score:.4f}")

    # Interpretation
    if score > 0.5:
        print("✅ Good clustering")
    elif score > 0.3:
        print("⚠ Average clustering")
    else:
        print("❌ Poor clustering")

if __name__ == "__main__":
    evaluate_clustering()