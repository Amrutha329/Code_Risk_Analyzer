import git
import pandas as pd

# Connect to the cloned flask repository
repo = git.Repo("flask")

data = []

print("Extracting commit data... Please wait.")
count = 0

for commit in repo.iter_commits(max_count=500):
    count += 1
    if count % 50 == 0:
        print(f"Processed {count} commits")

    for file, stats in commit.stats.files.items():
        data.append({
            "commit_hash": commit.hexsha,
            "file_path": file,
            "message": commit.message.lower(),
            "lines_added": stats["insertions"],
            "lines_deleted": stats["deletions"],
            "total_changes": stats["lines"]
        })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("raw_commit_data.csv", index=False)

print("Raw commit data saved successfully!")
