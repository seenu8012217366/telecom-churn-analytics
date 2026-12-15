from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder \
    .appName("TelecomWindow") \
    .getOrCreate()

df = spark.read.csv(
    "data/Raw/telecom.csv",
    header=True,
    inferSchema=True
)

# Create Total Charge

df = df.withColumn(
    "Total_Charge",
    col("Day Charge")
    + col("Eve Charge")
    + col("Night Charge")
    + col("Intl Charge")
)

# Window Spec

window_spec = Window.orderBy(
    col("Total_Charge").desc()
)

# Rank

df_rank = df.withColumn(
    "Rank",
    rank().over(window_spec)
)

# Dense Rank

df_rank = df_rank.withColumn(
    "Dense_Rank",
    dense_rank().over(window_spec)
)

print("\nTOP REVENUE CUSTOMERS")

df_rank.select(
    "Phone Number",
    "Total_Charge",
    "Rank",
    "Dense_Rank"
).show(20)

spark.stop()