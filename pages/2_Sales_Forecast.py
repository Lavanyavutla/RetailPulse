import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# Page Configuration
# ===============================

st.set_page_config(
    page_title="Sales Forecast",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Sales Forecast")

st.write("30-Day Sales Forecast using Facebook Prophet")

# ===============================
# Load Forecast Data
# ===============================

forecast = pd.read_csv(
    "outputs/predictions/sales_forecast.csv"
)

forecast["ds"] = pd.to_datetime(forecast["ds"])

# ===============================
# Forecast KPIs
# ===============================

st.subheader("📊 Forecast Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Forecast Days",
    len(forecast)
)

col2.metric(
    "Average Predicted Sales",
    f"R$ {forecast['yhat'].mean():,.2f}"
)

col3.metric(
    "Maximum Predicted Sales",
    f"R$ {forecast['yhat'].max():,.2f}"
)

st.divider()

# ===============================
# Forecast Line Chart
# ===============================

st.subheader("📈 Sales Forecast Trend")

fig = px.line(
    forecast,
    x="ds",
    y="yhat",
    title="Predicted Sales",
    markers=True
)

st.plotly_chart(fig, use_container_width=True)

# ===============================
# Confidence Interval
# ===============================

st.subheader("📉 Prediction Confidence Interval")

fig = px.line(
    forecast,
    x="ds",
    y=["yhat_lower", "yhat", "yhat_upper"],
    title="Forecast Confidence"
)

st.plotly_chart(fig, use_container_width=True)

# ===============================
# Forecast Table
# ===============================

st.subheader("📋 Forecast Data")

st.dataframe(
    forecast,
    use_container_width=True
)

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