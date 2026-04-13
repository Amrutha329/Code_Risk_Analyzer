import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import classification_report

print("Loading file-level dataset...")

df = pd.read_csv("file_level_dataset.csv")

# Features and Target
X = df[["lines_added", "lines_deleted", "total_changes", "num_commits", "churn_ratio"]]
y = df["high_risk"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Models to Compare
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42)
}

print("\n=== Train-Test Evaluation ===\n")

best_model = None
best_f1 = 0

for name, model in models.items():
    print(f"\n----- {name} -----")
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print(classification_report(y_test, preds))

    # Track best model using F1-score (macro average)
    f1 = np.mean(cross_val_score(model, X, y, cv=5, scoring="f1"))
    if f1 > best_f1:
        best_f1 = f1
        best_model = model

print("\n=== Cross-Validation (5-Fold F1 Score) ===\n")

for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5, scoring="f1")
    print(f"{name} → Mean F1: {np.mean(scores):.3f}")

# Use Random Forest as chosen model (based on earlier results)
final_model = RandomForestClassifier(random_state=42)
final_model.fit(X_train, y_train)

# Probability Scores
probs = final_model.predict_proba(X_test)[:, 1]

print("\n=== Sample Risk Scores ===\n")
for i in range(min(10, len(probs))):
    print(f"Actual: {y_test.iloc[i]} | Risk Score: {probs[i]:.3f}")

# Threshold Tuning
threshold = 0.7
custom_preds = (probs >= threshold).astype(int)

print(f"\n=== Evaluation with Threshold = {threshold} ===\n")
print(classification_report(y_test, custom_preds))

# Feature Importance
importances = final_model.feature_importances_

print("\n=== Feature Importance (Random Forest) ===\n")
for feature, importance in zip(X.columns, importances):
    print(f"{feature}: {importance:.4f}")

# Save Model
joblib.dump(final_model, "best_model.pkl")
print("\nModel saved as best_model.pkl")
