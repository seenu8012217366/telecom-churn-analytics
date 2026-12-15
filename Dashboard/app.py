import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Telecom Churn Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Telecom Churn Analytics Dashboard")
st.markdown("---")

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

engine = sqlalchemy.create_engine(
    "mssql+pyodbc://@DESKTOP-6J56OGM/TelecomAnalytics?"
    "driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

query = """
SELECT *
FROM telecom_customers
"""

df = pd.read_sql(query, engine)

# --------------------------------------------------
# CREATE TOTAL CHARGE IF NOT EXISTS
# --------------------------------------------------

if "Total_Charge" not in df.columns:
    df["Total_Charge"] = (
        df["Day Charge"]
        + df["Eve Charge"]
        + df["Night Charge"]
        + df["Intl Charge"]
    )

# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------

total_customers = len(df)
churn_customers = len(df[df["Churn"] == 1]) if df["Churn"].dtype != bool else len(df[df["Churn"] == True])

churn_rate = round(
    (churn_customers / total_customers) * 100,
    2
)

total_revenue = round(df["Total_Charge"].sum(), 2)

avg_revenue = round(df["Total_Charge"].mean(), 2)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Customers", f"{total_customers:,}")
c2.metric("Churn Customers", f"{churn_customers:,}")
c3.metric("Churn Rate", f"{churn_rate}%")
c4.metric("Total Revenue", f"${total_revenue:,.2f}")

st.markdown("---")

# --------------------------------------------------
# CHURN DISTRIBUTION
# --------------------------------------------------

st.subheader("Customer Churn Distribution")

churn_df = (
    df.groupby("Churn")
    .size()
    .reset_index(name="Customers")
)

fig1 = px.pie(
    churn_df,
    names="Churn",
    values="Customers",
    title="Churn vs Non-Churn"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# CUSTOMER SERVICE ANALYSIS
# --------------------------------------------------

st.subheader("Customer Service Calls Analysis")

service_df = (
    df.groupby("CustServ Calls")
    .size()
    .reset_index(name="Customers")
)

fig2 = px.bar(
    service_df,
    x="CustServ Calls",
    y="Customers",
    color="Customers",
    title="Customer Service Calls Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# TOP REVENUE CUSTOMERS
# --------------------------------------------------

st.subheader("Top Revenue Customers")

top_customers = (
    df.sort_values("Total_Charge", ascending=False)
    [["Phone Number", "Total_Charge"]]
    .head(10)
)

st.dataframe(
    top_customers,
    use_container_width=True
)

# --------------------------------------------------
# USAGE ANALYSIS
# --------------------------------------------------

st.subheader("Usage Analysis")

usage_df = pd.DataFrame({
    "Category": [
        "Day",
        "Evening",
        "Night",
        "International"
    ],
    "Minutes": [
        df["Day Mins"].mean(),
        df["Eve Mins"].mean(),
        df["Night Mins"].mean(),
        df["Intl Mins"].mean()
    ]
})

fig3 = px.bar(
    usage_df,
    x="Category",
    y="Minutes",
    color="Category",
    title="Average Usage by Category"
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# DATA PREVIEW
# --------------------------------------------------

st.subheader("Data Preview")

st.dataframe(
    df.head(20),
    use_container_width=True
)

st.success("✅ Data loaded from SQL Server successfully")