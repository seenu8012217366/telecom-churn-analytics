from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TelecomSQL") \
    .getOrCreate()

# Read Data
df = spark.read.csv(
    "data/Raw/telecom.csv",
    header=True,
    inferSchema=True
)

# Create Temp View
df.createOrReplaceTempView("telecom")

print("\nTotal Customers and Churn")

spark.sql("""
SELECT
COUNT(*) AS total_customers,
SUM(CASE WHEN Churn = true THEN 1 ELSE 0 END) AS churn_customers
FROM telecom
""").show()

print("\nAverage Usage")

spark.sql("""
SELECT
ROUND(AVG(`Day Mins`),2) AS avg_day_mins,
ROUND(AVG(`Night Mins`),2) AS avg_night_mins
FROM telecom
""").show()

print("\nCustomer Service Call Analysis")

spark.sql("""
SELECT
`CustServ Calls`,
COUNT(*) AS customers
FROM telecom
GROUP BY `CustServ Calls`
ORDER BY customers DESC
""").show()

print("\nRevenue Analysis")

spark.sql("""
SELECT
CAST(
ROUND(
SUM(`Day Charge`
+ `Eve Charge`
+ `Night Charge`
+ `Intl Charge`)
,2) AS DECIMAL(20,2)
)
AS total_revenue
FROM telecom
""").show()

spark.stop()