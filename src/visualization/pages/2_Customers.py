import streamlit as st
import plotly.express as px
from utils.data_loader import load_customers, load_churn

import sys
from pathlib import Path

# Add src/visualization to Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))


st.title("👥 Customer Intelligence")

customers = load_customers()
churn = load_churn()

# KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", len(customers))
col2.metric("Total Revenue", f"{customers['Monetary'].sum():,.0f}")
col3.metric("High Risk", (churn['Churn_Prob'] == 1).sum())

# Sidebar filter
with st.sidebar:
    st.header("Filters")
    segments = st.multiselect(
        "Select Segment",
        customers['Segment'].unique(),
        default=list(customers['Segment'].unique())
    )

customers = customers[customers['Segment'].isin(segments)]

# Segment chart
segment_counts = customers['Segment'].value_counts().reset_index()
segment_counts.columns = ['Segment', 'Count']
segment_counts = segment_counts.sort_values('Count', ascending=False)

fig1 = px.bar(
    segment_counts,
    x='Segment',
    y='Count',
    title="Customer Segmentation Distribution",
    text='Count'
)

st.plotly_chart(fig1, use_container_width=True)

# Churn chart
fig2 = px.histogram(
    churn,
    x="Churn_Prob",
    title="Churn Distribution"
)

st.plotly_chart(fig2, use_container_width=True)