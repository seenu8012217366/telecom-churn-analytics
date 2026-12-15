import pandas as pd
import sqlalchemy

engine = sqlalchemy.create_engine(
    "mssql+pyodbc://@DESKTOP-6J56OGM/TelecomAnalytics?"
    "driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

df = pd.read_sql(
    "SELECT TOP 5 * FROM telecom_customers",
    engine
)

print(df)