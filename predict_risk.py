import joblib
import numpy as np
import pandas as pd

# Load trained model
model = joblib.load("best_model.pkl")

print("Enter file metrics to predict risk:\n")

lines_added = float(input("Lines Added: "))
lines_deleted = float(input("Lines Deleted: "))
total_changes = float(input("Total Changes: "))
num_commits = float(input("Number of Commits: "))

# Compute churn_ratio
churn_ratio = total_changes / num_commits if num_commits != 0 else 0

features = pd.DataFrame([{
    "lines_added": lines_added,
    "lines_deleted": lines_deleted,
    "total_changes": total_changes,
    "num_commits": num_commits,
    "churn_ratio": churn_ratio
}])

risk_probability = model.predict_proba(features)[0][1]

print(f"\nPredicted Risk Score: {risk_probability:.3f}")

# Apply threshold
threshold = 0.7
if risk_probability >= threshold:
    print("Classification: HIGH RISK")
else:
    print("Classification: LOW RISK")
