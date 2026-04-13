import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_model.pkl")

# Load dataset
df = pd.read_csv("file_level_dataset.csv")

# Select features
features = df[["lines_added", "lines_deleted", "total_changes", "num_commits", "churn_ratio"]]

# Predict probabilities
df["risk_score"] = model.predict_proba(features)[:, 1]

# Classify using threshold
threshold = 0.7
df["risk_label"] = df["risk_score"].apply(lambda x: "HIGH" if x >= threshold else "LOW")

# Sort by highest risk
df_sorted = df.sort_values(by="risk_score", ascending=False)

# Save output
df_sorted.to_csv("risk_predictions.csv", index=False)

print("Risk prediction completed.")
print("\nTop 10 High-Risk Files:\n")
print(df_sorted[["file_path", "risk_score", "risk_label"]].head(10))
