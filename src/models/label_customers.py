import pandas as pd

def label_customers():
    print("🚀 Labeling customers...")

    df = pd.read_csv("data/processed/segmented_customers.csv")

    # Get average values per cluster
    cluster_summary = df.groupby('Cluster')[['Recency','Frequency','Monetary']].mean()
    print("\nCluster Summary:\n", cluster_summary)

    # Sort clusters by Monetary (high value customers)
    sorted_clusters = cluster_summary.sort_values(by='Monetary', ascending=False).index

    # Create mapping
    labels = {
        sorted_clusters[0]: 'VIP',
        sorted_clusters[1]: 'Loyal',
        sorted_clusters[2]: 'Regular',
        sorted_clusters[3]: 'Low Value'
    }

    df['Segment'] = df['Cluster'].map(labels)

    print(df[['Cluster','Segment']].head())

    # Save
    df.to_csv("data/processed/labeled_customers.csv", index=False)

    print("✅ Labeled customers saved")

if __name__ == "__main__":
    label_customers()