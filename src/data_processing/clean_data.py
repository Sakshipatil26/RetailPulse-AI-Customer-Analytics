import pandas as pd

def clean_data():
    print("🚀 Starting data cleaning...")

    df = pd.read_csv("data/raw/sales.csv", encoding='latin1')

    print("Original Shape:", df.shape)

    # -------------------------------
    # REMOVE MISSING CUSTOMER IDs
    # -------------------------------
    df = df.dropna(subset=['CustomerID'])

    # -------------------------------
    # REMOVE CANCELLATIONS
    # InvoiceNo starting with 'C'
    # -------------------------------
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

    # -------------------------------
    # REMOVE NEGATIVE OR ZERO VALUES
    # -------------------------------
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

    # -------------------------------
    # DATE CONVERSION
    # -------------------------------
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # -------------------------------
    # FEATURE: TOTAL PRICE
    # -------------------------------
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

    # -------------------------------
    # REMOVE DUPLICATES
    # -------------------------------
    df = df.drop_duplicates()

    print("Cleaned Shape:", df.shape)

    # Save cleaned data
    df.to_csv("data/processed/cleaned_data.csv", index=False)

    print("✅ Data cleaning completed!")

if __name__ == "__main__":
    clean_data()