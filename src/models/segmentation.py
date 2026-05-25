import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import os
import joblib


def segment_customers():
    print("🚀 Starting segmentation...")

    # -------------------------------
    # LOAD DATA
    # -------------------------------
    df = pd.read_csv("data/processed/rfm.csv")

    print("Data Shape:", df.shape)
    print(df.head())

     # -------------------------------
    # CLEAN DATA
    # -------------------------------
    df = df.drop(columns=['Unnamed: 0'], errors='ignore')

    print("Data Shape:", df.shape)
    print(df.head())



    # -------------------------------
    # SELECT ONLY RFM FEATURES 
    # -------------------------------
    X = df[['Recency', 'Frequency', 'Monetary']]

    # -------------------------------
    # FEATURE SCALING
    # -------------------------------
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    print("✅ Data scaled")

    # -------------------------------
    # ELBOW METHOD (FAST VERSION)
    # -------------------------------
    inertia = []

    print("📊 Running Elbow Method...")

    for k in range(1, 6):   # reduced range for speed
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

    # Plot Elbow Curve
    plt.figure(figsize=(8,5))
    plt.plot(range(1,6), inertia, marker='o')
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters")
    plt.ylabel("Inertia")
    plt.savefig("reports/elbow_method.png")
    plt.show()

    # -------------------------------
    # FINAL MODEL
    # -------------------------------
    print("🤖 Training KMeans model...")

    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    df['Cluster'] = kmeans.fit_predict(X_scaled)

    print("Cluster Counts:")
    print(df['Cluster'].value_counts())


    os.makedirs("models", exist_ok=True)

     # -------------------------------
    # SAVE MODEL + SCALER
    # -------------------------------
    joblib.dump(kmeans, "models/kmeans_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    print("✅ Model & scaler saved!")

    # -------------------------------
    # SAVE DATA
    # -------------------------------
    df.to_csv("data/processed/segmented_customers.csv", index=False)

    print("✅ Segmentation completed and file saved!")

    # -------------------------------
    # VISUALIZATION
    # -------------------------------
    plt.figure(figsize=(8,5))
    plt.scatter(df['Recency'], df['Monetary'], c=df['Cluster'], cmap='viridis')
    plt.xlabel("Recency")
    plt.ylabel("Monetary")
    plt.title("Customer Segments")
    plt.colorbar(label='Cluster')
    plt.savefig("reports/customer_segments.png")
    plt.show()

# -------------------------------
# RUN SCRIPT
# -------------------------------
if __name__ == "__main__":
    segment_customers()