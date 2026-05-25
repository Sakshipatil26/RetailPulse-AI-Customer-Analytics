import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def create_dataset(data, time_step=30):
    X, y = [], []

    for i in range(len(data) - time_step):
        X.append(data[i:(i + time_step)])
        y.append(data[i + time_step])

    return np.array(X), np.array(y)

def run_lstm():
    print("🚀 Running LSTM model...")

    df = pd.read_csv("data/processed/timeseries.csv")

    data = df['Sales'].values.reshape(-1,1)

    # -------------------------------
    # SCALING
    # -------------------------------
    scaler = MinMaxScaler()
    data_scaled = scaler.fit_transform(data)

    # -------------------------------
    # CREATE SEQUENCES
    # -------------------------------
    time_step = 30
    X, y = create_dataset(data_scaled, time_step)

    # Reshape for LSTM
    X = X.reshape(X.shape[0], X.shape[1], 1)

    # -------------------------------
    # MODEL
    # -------------------------------
    model = Sequential()
    model.add(LSTM(50, return_sequences=True, input_shape=(time_step,1)))
    model.add(LSTM(50))
    model.add(Dense(1))

    model.compile(loss='mean_squared_error', optimizer='adam')

    model.fit(X, y, epochs=10, batch_size=32)

    print("✅ LSTM model trained")

    # Save model
    model.save("models/lstm_model.h5")

    print("✅ LSTM model saved!")

if __name__ == "__main__":
    run_lstm()