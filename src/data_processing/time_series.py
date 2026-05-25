import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller

def prepare_timeseries():
    print("🚀 Preparing time series...")

    df = pd.read_csv("data/processed/cleaned_data.csv")

    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    ts = df.groupby(df['InvoiceDate'].dt.date)['TotalPrice'].sum()
    ts.index = pd.to_datetime(ts.index)

    # -------------------------------
    # PLOT
    # -------------------------------
    plt.figure(figsize=(12,5))
    plt.plot(ts)
    plt.title("Daily Sales")
    plt.show()

    # -------------------------------
    # DECOMPOSITION
    # -------------------------------
    decomposition = seasonal_decompose(ts, model='additive', period=30)
    decomposition.plot()
    plt.show()

    # -------------------------------
    # STATIONARITY TEST (ADF)
    # -------------------------------
    result = adfuller(ts)

    print("\nADF Statistic:", result[0])
    print("p-value:", result[1])

    if result[1] < 0.05:
        print("✅ Data is stationary")
    else:
        print("⚠ Data is NOT stationary")

    # Save
    ts_df = ts.reset_index()
    ts_df.columns = ['Date', 'Sales']

    ts_df.to_csv("data/processed/timeseries.csv", index=False)

    print("✅ Time series ready!")

if __name__ == "__main__":
    prepare_timeseries()