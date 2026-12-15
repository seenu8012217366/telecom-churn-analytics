from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import builtins

# Create Spark Session

spark = SparkSession.builder \
    .appName("TelecomChurnAnalysis") \
    .getOrCreate()

# Read Data

df = spark.read.csv(
    "data/Raw/telecom.csv",
    header=True,
    inferSchema=True
)

# Create Total Minutes

df = df.withColumn(
    "Total_Minutes",
    col("Day Mins")
    + col("Eve Mins")
    + col("Night Mins")
    + col("Intl Mins")
)

# Create Total Charge

df = df.withColumn(
    "Total_Charge",
    col("Day Charge")
    + col("Eve Charge")
    + col("Night Charge")
    + col("Intl Charge")
)

# Create Usage Category

df = df.withColumn(
    "Usage_Category",
    when(col("Total_Minutes") > 800, "Heavy")
    .when(col("Total_Minutes") > 500, "Medium")
    .otherwise("Low")
)

print("\n" + "="*60)
print("TELECOM CHURN ANALYSIS")
print("="*60)

# Total Customers

total_customers = df.count()

# Churn Customers

churn_customers = df.filter(
    col("Churn") == True
).count()

# Churn Rate
churn_rate = (
    churn_customers / total_customers
) * 100

churn_rate = builtins.round(
    churn_rate,
    2
)

print(f"\nTotal Customers : {total_customers}")
print(f"Churn Customers : {churn_customers}")
print(f"Churn Rate : {churn_rate}%")

# Revenue Analysis

print("\nRevenue Summary")

df.agg(
    round(
        sum("Total_Charge"),
        2
    ).alias("Total_Revenue")
).show(1, False)

# Revenue By Usage Category

print("\nRevenue By Usage Category")

df.groupBy(
    "Usage_Category"
).agg(
    round(
        sum("Total_Charge"),
        2
    ).alias("Revenue"),
    count("*").alias("Customers")
).orderBy(
    desc("Revenue")
).show()

# Churn By Usage Category

print("\nChurn By Usage Category")

df.groupBy(
    "Usage_Category"
).agg(
    count("*").alias("Customers"),
    sum(
        when(
            col("Churn") == True,
            1
        ).otherwise(0)
    ).alias("Churned_Customers")
).show()

# High Revenue Customers

print("\nTop 10 Revenue Customers")

df.orderBy(
    desc("Total_Charge")
).select(
    "Phone Number",
    "Total_Charge",
    "Usage_Category"
).show(10, False)

# Customer Service Impact

print("\nCustomer Service Call Analysis")

df.groupBy(
    "CustServ Calls"
).agg(
    count("*").alias("Customers")
).orderBy(
    desc("Customers")
).show()

print("\nAnalysis Completed Successfully")

spark.stop()