from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Create Spark Session
spark = SparkSession.builder \
    .appName("TelecomAnalytics") \
    .getOrCreate()

# Read CSV

df = spark.read.csv(
    "data/Raw/telecom.csv",
    header=True,
    inferSchema=True
)

print("\nOriginal Count :", df.count())

# Total Minutes

df = df.withColumn(
    "Total_Minutes",
    col("Day Mins")
    + col("Eve Mins")
    + col("Night Mins")
    + col("Intl Mins")
)

# Total Charge

df = df.withColumn(
    "Total_Charge",
    col("Day Charge")
    + col("Eve Charge")
    + col("Night Charge")
    + col("Intl Charge")
)

# Usage Category

df = df.withColumn(
    "Usage_Category",
    when(col("Total_Minutes") > 800, "Heavy")
    .when(col("Total_Minutes") > 500, "Medium")
    .otherwise("Low")
)

print("\nSchema")

df.printSchema()

print("\nSample Data")

df.select(
    "Phone Number",
    "Total_Minutes",
    "Total_Charge",
    "Usage_Category"
).show(10)

# Revenue By Category

print("\nRevenue By Category")

df.groupBy(
    "Usage_Category"
).agg(
    round(sum("Total_Charge"), 2).alias("Revenue"),
    count("*").alias("Customers")
).show()

print("\nPySpark Processing Completed")

spark.stop()