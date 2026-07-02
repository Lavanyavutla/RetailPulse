import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# Page Configuration
# ===============================

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Customer Segmentation")

st.write("Customer Segments generated using K-Means Clustering")

# ===============================
# Load Data
# ===============================

df = pd.read_csv("outputs/clean_data/segmented_customers.csv")

summary = pd.read_csv("outputs/clean_data/cluster_summary.csv")

# ===============================
# KPI
# ===============================

st.subheader("Cluster Distribution")

cluster_count = (
    df["Cluster"]
      .value_counts()
      .sort_index()
      .reset_index()
)

cluster_count.columns = ["Cluster", "Customers"]

fig = px.bar(
    cluster_count,
    x="Cluster",
    y="Customers",
    color="Cluster",
    text="Customers",
    title="Customers in Each Cluster"
)

st.plotly_chart(fig, use_container_width=True)

# ===============================
# Cluster Summary
# ===============================

st.subheader("Cluster Summary")

st.dataframe(summary, use_container_width=True)

# ===============================
# Customer Sample
# ===============================

st.subheader("Sample Customers")

st.dataframe(df.head(20), use_container_width=True)

st.divider()

st.markdown("""
---
### 📊 RetailPulse Dashboard

Developed by **Your Name**

#### Technologies Used

- Python
- Streamlit
- Plotly
- Pandas
- Scikit-Learn
- Prophet

© 2026 RetailPulse Project
""")