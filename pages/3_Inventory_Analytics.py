import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Inventory Analytics",
    page_icon="📦",
    layout="wide"
)

# Load Data
df = pd.read_csv("outputs/clean_data/feature_engineered_data.csv")

# Page Title
st.title("📦 Inventory Analytics")
st.write("Inventory and Product Performance Dashboard")

# Preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# -------------------------------
# Top Selling Product Categories
# -------------------------------

st.subheader("🏆 Top 10 Best-Selling Product Categories")

top_products = (
    df["product_category_name_english"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_products.columns = ["Category", "Orders"]

fig = px.bar(
    top_products,
    x="Orders",
    y="Category",
    orientation="h",
    color="Orders",
    text="Orders",
    title="Top 10 Product Categories"
)

fig.update_layout(yaxis=dict(categoryorder="total ascending"))

st.plotly_chart(fig, use_container_width=True)

# -------------------------------
# Top Revenue Generating Categories
# -------------------------------

st.subheader("💰 Top 10 Revenue Generating Categories")

revenue_category = (
    df.groupby("product_category_name_english")["payment_value"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

revenue_category.columns = ["Category", "Revenue"]

fig = px.bar(
    revenue_category,
    x="Revenue",
    y="Category",
    orientation="h",
    color="Revenue",
    text_auto=".2s",
    title="Top 10 Revenue Generating Categories"
)

fig.update_layout(
    yaxis=dict(categoryorder="total ascending"),
    xaxis_title="Revenue (R$)",
    yaxis_title="Product Category"
)

st.plotly_chart(fig, use_container_width=True)


# ----------------------------------
# Product Price Distribution
# ----------------------------------

st.subheader("💵 Product Price Distribution")

fig = px.histogram(
    df,
    x="price",
    nbins=50,
    title="Distribution of Product Prices",
    color_discrete_sequence=["royalblue"]
)

fig.update_layout(
    xaxis_title="Product Price (R$)",
    yaxis_title="Number of Products"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------
# Payment Type Distribution
# ----------------------------------

st.divider()

st.subheader("💳 Payment Type Distribution")

payment = (
    df["payment_type"]
    .value_counts()
    .reset_index()
)

payment.columns = ["Payment Type", "Count"]

fig = px.pie(
    payment,
    names="Payment Type",
    values="Count",
    hole=0.4,
    title="Payment Methods Used by Customers"
)

st.plotly_chart(fig, use_container_width=True)


# ----------------------------------
# Download Reports
# ----------------------------------

st.divider()

st.subheader("📥 Download Reports")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Complete Dataset",
    data=csv,
    file_name="retail_dataset.csv",
    mime="text/csv"
)




# State Filter

states = sorted(df["customer_state"].dropna().unique())

selected_state = st.sidebar.selectbox(
    "Select State",
    ["All"] + states
)


