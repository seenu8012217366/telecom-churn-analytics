import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# Load data
df = pd.read_csv("data/Raw/telecom.csv")

# Convert categorical columns
le = LabelEncoder()

for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = le.fit_transform(df[col])

# Target column
target = "Churn"

X = df.drop(target, axis=1)
y = df[target]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)

print(f"Model Accuracy: {acc:.2f}")

# Save model
os.makedirs("outputs", exist_ok=True)
joblib.dump(model, "outputs/model.pkl")

print("Model Saved Successfully")