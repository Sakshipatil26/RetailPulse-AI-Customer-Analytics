import pandas as pd

def create_features():
    print("🚀 Creating RFM features...")

    df = pd.read_csv("data/processed/cleaned_data.csv")

    # Convert date
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Latest date
    latest_date = df['InvoiceDate'].max()

    # Recency
    df['Recency'] = (latest_date - df['InvoiceDate']).dt.days

    # Frequency
    freq = df.groupby('CustomerID')['InvoiceNo'].nunique()

    # Monetary
    monetary = df.groupby('CustomerID')['TotalPrice'].sum()

    # RFM table
    rfm = pd.DataFrame({
        'Recency': df.groupby('CustomerID')['Recency'].min(),
        'Frequency': freq,
        'Monetary': monetary
    })

    # Normalize (important for clustering)
    rfm = rfm.reset_index()
    
    rfm['Recency'] = rfm['Recency'].astype(int)
    rfm['Frequency'] = rfm['Frequency'].astype(int)
    rfm['Monetary'] = rfm['Monetary'].astype(float)

    # Save
    rfm.to_csv("data/processed/rfm.csv")

    print("✅ RFM file saved")

if __name__ == "__main__":
    create_features()