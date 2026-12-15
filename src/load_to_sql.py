import pandas as pd
import sqlalchemy
import pyodbc

# Test SQL Server connection
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-6J56OGM;"
    "Trusted_Connection=yes;"
)

print("Connected Successfully")

# Read processed data
df = pd.read_csv(
    "data/processed/telecom_processed.csv"
)

# SQLAlchemy engine
engine = sqlalchemy.create_engine(
    "mssql+pyodbc://@DESKTOP-6J56OGM/TelecomAnalytics?"
    "driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

# Load into SQL Server
df.to_sql(
    "telecom_customers",
    engine,
    if_exists="replace",
    index=False
)

print("Data Loaded Successfully")