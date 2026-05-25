import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_absolute_percentage_error

def run_forecast():
    print("🚀 Forecasting...")

    df = pd.read_csv("data/processed/timeseries.csv")

    df = df.rename(columns={'Date':'ds','Sales':'y'})
    df['ds'] = pd.to_datetime(df['ds'])

    # -------------------------------
    # TRAIN / TEST SPLIT
    # -------------------------------
    train = df[:-30]
    test = df[-30:]

    model = Prophet()
    model.fit(train)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    # -------------------------------
    # EVALUATION
    # -------------------------------
    y_true = test['y']
    y_pred = forecast['yhat'][-30:]

    mape = mean_absolute_percentage_error(y_true, y_pred)
    print(f"✅ MAPE: {mape:.4f}")

    # -------------------------------
    # COMPONENT PLOTS
    # -------------------------------
    fig1 = model.plot(forecast)
    fig1.savefig("reports/forecast_plot.png")

    fig2 = model.plot_components(forecast)
    fig2.savefig("reports/forecast_components.png")

    # Save
    forecast[['ds','yhat']].to_csv("data/processed/forecast.csv", index=False)

    print("✅ Forecast saved!")

if __name__ == "__main__":
    run_forecast()