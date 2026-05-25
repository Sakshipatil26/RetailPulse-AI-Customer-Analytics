import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
import plotly.express as px
from utils.data_loader import load_inventory


st.title("📦 Inventory Optimization")

inventory = load_inventory()

# Sidebar
with st.sidebar:
    st.header("Inventory Control")
    stock = st.slider("Current Stock", 500, 2000, 1000)

# KPIs
col1, col2 = st.columns(2)

col1.metric("Avg Stock", f"{inventory['Recommended_Stock'].mean():.0f}")
col2.metric("Min Stock", f"{inventory['Recommended_Stock'].min():.0f}")

# Chart
fig1 = px.line(
    inventory,
    x='Date',
    y='Recommended_Stock',
    title="Recommended Stock"
)

st.plotly_chart(fig1, use_container_width=True)

# Adjusted stock
inventory['Adjusted'] = inventory['Recommended_Stock'] - stock

fig2 = px.line(
    inventory,
    x='Date',
    y='Adjusted',
    title="Adjusted Stock Plan"
)

st.plotly_chart(fig2, use_container_width=True)