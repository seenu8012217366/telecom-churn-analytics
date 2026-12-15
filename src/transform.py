import pandas as pd
import numpy as np

# Read dataset
df = pd.read_csv("data/raw/telecom.csv")

print("Original Shape :", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Handle null values
df = df.fillna(0)

# Create Total Minutes
df["Total_Minutes"] = (
    df["Day Mins"]
    + df["Eve Mins"]
    + df["Night Mins"]
    + df["Intl Mins"]
)

# Create Total Charge
df["Total_Charge"] = (
    df["Day Charge"]
    + df["Eve Charge"]
    + df["Night Charge"]
    + df["Intl Charge"]
)

# Customer Usage Category
df["Usage_Category"] = np.where(
    df["Total_Minutes"] > 800,
    "Heavy",
    np.where(
        df["Total_Minutes"] > 500,
        "Medium",
        "Low"
    )
)

# Save processed dataset
df.to_csv(
    "data/processed/telecom_processed.csv",
    index=False
)

print("Processed Shape :", df.shape)

print(
    df[
        [
            "Total_Minutes",
            "Total_Charge",
            "Usage_Category"
        ]
    ].head()
)