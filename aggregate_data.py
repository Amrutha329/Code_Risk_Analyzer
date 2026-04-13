import pandas as pd

print("Loading labeled dataset...")

df = pd.read_csv("labeled_data.csv")

# Aggregate by file
file_df = df.groupby("file_path").agg({
    "lines_added": "sum",
    "lines_deleted": "sum",
    "total_changes": "sum",
    "bug_label": "sum",
    "commit_hash": "count"
}).reset_index()

file_df.rename(columns={"commit_hash": "num_commits"}, inplace=True)

file_df["high_risk"] = file_df["bug_label"].apply(lambda x: 1 if x > 0 else 0)

file_df["churn_ratio"] = file_df["total_changes"] / file_df["num_commits"]

file_df.to_csv("file_level_dataset.csv", index=False)


print("File-level dataset saved successfully!")
