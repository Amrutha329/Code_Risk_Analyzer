import pandas as pd

print("Loading raw dataset...")

df = pd.read_csv("raw_commit_data.csv")

bug_keywords = ["fix", "bug", "error", "issue", "patch"]

df["bug_label"] = df["message"].apply(
    lambda x: 1 if any(word in str(x) for word in bug_keywords) else 0
)

df.to_csv("labeled_data.csv", index=False)

print("Labeled dataset saved successfully!")
