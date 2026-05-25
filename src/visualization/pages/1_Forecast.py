import sys
from pathlib import Path

# Add src/visualization to Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
import plotly.express as px
from utils.data_loader import load_forecast


st.title("📈 Demand Forecasting")

forecast = load_forecast()

# Sidebar controls
with st.sidebar:
    st.header("⚙ Forecast Controls")
    factor = st.slider("Demand Multiplier", 0.5, 2.0, 1.0)

# Adjusted forecast
forecast['Adjusted'] = forecast['yhat'] * factor

# KPIs
col1, col2 = st.columns(2)

col1.metric("Avg Forecast", f"{forecast['yhat'].mean():.0f}")
col2.metric("Adjusted Forecast", f"{forecast['Adjusted'].mean():.0f}")

# Chart
fig = px.line(
    forecast,
    x='ds',
    y=['yhat', 'Adjusted'],
    title="Forecast vs Adjusted Demand"
)

st.plotly_chart(fig, use_container_width=True)

st.download_button(
    "📥 Download Forecast",
    forecast.to_csv(index=False),
    file_name="forecast.csv"
)