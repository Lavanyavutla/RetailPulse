import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# Page Configuration
# ===============================

st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

# ===============================
# Load Data
# ===============================

df = pd.read_csv("outputs/clean_data/feature_engineered_data.csv")

# ===============================
# Dashboard Title
# ===============================

st.title("📊 RetailPulse Dashboard")

st.markdown("### AI-Powered Retail Analytics Dashboard")

st.write("Welcome to RetailPulse!")

st.divider()

# ===============================
# KPI Calculations
# ===============================

total_orders = df["order_id"].nunique()
total_customers = df["customer_unique_id"].nunique()
total_revenue = df["payment_value"].sum()
average_order = df["payment_value"].mean()

# ===============================
# KPI Cards
# ===============================

st.subheader("📌 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Total Customers", f"{total_customers:,}")
col3.metric("Total Revenue", f"R$ {total_revenue:,.2f}")
col4.metric("Average Order Value", f"R$ {average_order:.2f}")



st.divider()

st.subheader("📈 Monthly Revenue Trend")

# Convert purchase timestamp to datetime
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

# Create Year-Month column
df["Month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

# Monthly revenue
monthly_sales = (
    df.groupby("Month")["payment_value"]
      .sum()
      .reset_index()
)

fig = px.line(
    monthly_sales,
    x="Month",
    y="payment_value",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig, use_container_width=True)


st.divider()

st.subheader("📦 Order Status Distribution")

status = (
    df["order_status"]
      .value_counts()
      .reset_index()
)

status.columns = ["Status", "Orders"]

fig = px.pie(
    status,
    values="Orders",
    names="Status",
    hole=0.4,
    title="Order Status"
)

st.plotly_chart(fig, use_container_width=True)


st.divider()

st.subheader("⭐ Customer Review Scores")

reviews = (
    df["review_score"]
      .value_counts()
      .sort_index()
      .reset_index()
)

reviews.columns = ["Score", "Count"]

fig = px.bar(
    reviews,
    x="Score",
    y="Count",
    title="Review Score Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🗺️ Customers by State")

states = (
    df["customer_state"]
      .value_counts()
      .reset_index()
)

states.columns = ["State", "Customers"]

fig = px.bar(
    states,
    x="State",
    y="Customers",
    title="Customer Distribution by State"
)

st.plotly_chart(fig, use_container_width=True)



# State Filter

states = sorted(df["customer_state"].dropna().unique())

selected_state = st.sidebar.selectbox(
    "Select State",
    ["All"] + states
)

# Date Filter

df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

min_date = df["order_purchase_timestamp"].min().date()

max_date = df["order_purchase_timestamp"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date]
)
if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    df = df[
        (df["order_purchase_timestamp"].dt.date >= start_date)
        &
        (df["order_purchase_timestamp"].dt.date <= end_date)
    ]
