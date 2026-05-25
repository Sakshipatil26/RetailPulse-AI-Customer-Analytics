import pandas as pd
import numpy as np
from prophet import Prophet
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

# -------------------------------
# LSTM HELPER
# -------------------------------
def create_dataset(data, time_step=30):
    X, y = [], []

    for i in range(len(data) - time_step):
        X.append(data[i:(i + time_step)])
        y.append(data[i + time_step])

    return np.array(X), np.array(y)

# -------------------------------
# MAIN FUNCTION
# -------------------------------
def hybrid_forecast():
    print("🚀 Running Hybrid Forecast...")

    df = pd.read_csv("data/processed/timeseries.csv")

    # -------------------------------
    # PROPHET MODEL
    # -------------------------------
    prophet_df = df.rename(columns={'Date':'ds','Sales':'y'})
    prophet_df['ds'] = pd.to_datetime(prophet_df['ds'])

    prophet_model = Prophet()
    prophet_model.fit(prophet_df)

    future = prophet_model.make_future_dataframe(periods=30)
    prophet_forecast = prophet_model.predict(future)

    # -------------------------------
    # LSTM MODEL
    # -------------------------------
    data = df['Sales'].values.reshape(-1,1)

    scaler = MinMaxScaler()
    data_scaled = scaler.fit_transform(data)

    time_step = 30
    X, y = create_dataset(data_scaled, time_step)

    X = X.reshape(X.shape[0], X.shape[1], 1)

    lstm_model = Sequential()
    lstm_model.add(LSTM(50, return_sequences=True, input_shape=(time_step,1)))
    lstm_model.add(LSTM(50))
    lstm_model.add(Dense(1))

    lstm_model.compile(loss='mean_squared_error', optimizer='adam')
    lstm_model.fit(X, y, epochs=5, batch_size=32, verbose=0)

    print("✅ LSTM trained")

    # Predict next 30 days
    last_sequence = data_scaled[-time_step:]
    lstm_preds = []

    for _ in range(30):
        pred = lstm_model.predict(last_sequence.reshape(1, time_step, 1), verbose=0)
        lstm_preds.append(pred[0][0])
        last_sequence = np.append(last_sequence[1:], pred)

    lstm_preds = scaler.inverse_transform(np.array(lstm_preds).reshape(-1,1)).flatten()

    # -------------------------------
    # COMBINE BOTH
    # -------------------------------
    prophet_preds = prophet_forecast['yhat'][-30:].values

    final_preds = (prophet_preds + lstm_preds) / 2

    result = pd.DataFrame({
        'Date': future['ds'][-30:],
        'Prophet': prophet_preds,
        'LSTM': lstm_preds,
        'Final_Forecast': final_preds
    })

    print(result.head())

    # Save
    result.to_csv("data/processed/hybrid_forecast.csv", index=False)

    print("✅ Hybrid forecast saved!")

if __name__ == "__main__":
    hybrid_forecast()