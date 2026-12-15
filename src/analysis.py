import pandas as pd

# Read processed dataset
df = pd.read_csv("data/processed/telecom_processed.csv")

print("\n" + "="*50)
print("TELECOM ANALYTICS REPORT")
print("="*50)

# Total Customers
total_customers = len(df)

# Churn Customers
churn_customers = len(df[df["Churn"] == True])

# Churn Rate
churn_rate = round(
    (churn_customers / total_customers) * 100,
    2
)

# Revenue
total_revenue = round(
    df["Total_Charge"].sum(),
    2
)

avg_revenue = round(
    df["Total_Charge"].mean(),
    2
)

print(f"\nTotal Customers : {total_customers}")
print(f"Churn Customers : {churn_customers}")
print(f"Churn Rate (%) : {churn_rate}")
print(f"Total Revenue : {total_revenue}")
print(f"Average Revenue : {avg_revenue}")

# Usage Category Analysis

print("\n" + "="*50)
print("USAGE CATEGORY ANALYSIS")
print("="*50)

usage_summary = (
    df.groupby("Usage_Category")
      .agg(
          Customers=("Phone Number", "count"),
          Revenue=("Total_Charge", "sum"),
          Avg_Revenue=("Total_Charge", "mean")
      )
)

print(usage_summary)

# Customer Service Analysis

print("\n" + "="*50)
print("CUSTOMER SERVICE ANALYSIS")
print("="*50)

cust_serv_summary = (
    df.groupby("CustServ Calls")
      .agg(
          Customers=("Phone Number", "count")
      )
      .sort_index()
)

print(cust_serv_summary)

# Top 10 Revenue Customers

print("\n" + "="*50)
print("TOP 10 REVENUE CUSTOMERS")
print("="*50)

top_revenue = (
    df.sort_values(
        by="Total_Charge",
        ascending=False
    )
    [
        [
            "Phone Number",
            "Total_Charge",
            "Usage_Category"
        ]
    ]
    .head(10)
)

print(top_revenue)

# Churn by Usage Category

print("\n" + "="*50)
print("CHURN BY USAGE CATEGORY")
print("="*50)

churn_summary = (
    df.groupby("Usage_Category")
      .agg(
          Customers=("Phone Number", "count"),
          Churned=("Churn", "sum")
      )
)

print(churn_summary)

print("\nAnalysis Completed Successfully")