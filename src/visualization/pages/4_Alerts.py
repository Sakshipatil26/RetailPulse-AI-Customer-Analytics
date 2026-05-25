import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
from utils.data_loader import load_churn, load_inventory


st.title("⚠ Alerts & Monitoring")

churn = load_churn()
inventory = load_inventory()

# Churn alert
# FIXED
high_risk = (churn['Churn_Prob'] > 0.7).sum()
churn_rate = high_risk / len(churn)

if churn_rate > 0.2:
    st.error(f"🚨 High churn risk: {churn_rate:.2%}")
else:
    st.success(f"✅ Churn under control: {churn_rate:.2%}")

# Inventory alert
low_stock_days = (inventory['Recommended_Stock'] < 1000).sum()

if low_stock_days > 0:
    st.warning(f"⚠ {low_stock_days} low stock days detected")
else:
    st.success("✅ Inventory healthy")