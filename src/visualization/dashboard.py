import streamlit as st

st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 RetailPulse AI Analytics Platform")

st.markdown("""
## 📌 Overview

RetailPulse is an end-to-end AI analytics system that provides:

- 📈 Demand Forecasting (Prophet + LSTM)
- 👥 Customer Segmentation (KMeans)
- ⚠ Churn Prediction (Classification Model)
- 📦 Inventory Optimization
- 📊 Business Intelligence Dashboard

---

## 🧠 System Architecture

Data → Processing → ML Models → Forecasting → Dashboard → Insights
""")

st.success("✅ System is running successfully")

st.info("👉 Use sidebar to navigate between modules")