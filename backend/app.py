from flask import Flask, jsonify, request
import requests
from flask_cors import CORS
import joblib
import pandas as pd
import os
import shutil
import subprocess
import time
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)
CORS(app)

# load model
model = joblib.load("best_model.pkl")

# mongo
client = MongoClient("mongodb://localhost:27017/")
db = client["code_risk_db"]
collection = db["analysis_history"]

TEMP_DIR = r"C:\coderisk_temp"
os.makedirs(TEMP_DIR, exist_ok=True)

@app.route("/")
def home():
    return "Backend running"

# ---------------- PREDICT SINGLE ----------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        d = request.json
        churn = d["total_changes"] / d["num_commits"] if d["num_commits"] else 0

        df = pd.DataFrame([{
            "lines_added": d["lines_added"],
            "lines_deleted": d["lines_deleted"],
            "total_changes": d["total_changes"],
            "num_commits": d["num_commits"],
            "churn_ratio": churn
        }])

        prob = model.predict_proba(df)[0][1]
        risk = round(prob * 100, 2)

        return jsonify({
            "risk_score": risk,
            "risk_label": "HIGH" if risk > 70 else "MEDIUM" if risk > 40 else "LOW"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------- ANALYZE REPO ----------------
@app.route("/analyze-repo", methods=["POST"])
def analyze_repo():
    clone_path = None
    try:
        repo_url = request.json["repo_url"]
        repo_name = repo_url.split("/")[-1].replace(".git", "") + "_" + str(int(time.time()))
        clone_path = os.path.join(TEMP_DIR, repo_name)

        # clean old folder if exists
        if os.path.exists(clone_path):
            shutil.rmtree(clone_path, ignore_errors=True)

        print("Cloning:", clone_path)

        r = subprocess.run(
            ["git", "clone", "--depth", "50", repo_url, clone_path],
            capture_output=True,
            text=True
        )

        if r.returncode != 0:
            print(r.stderr)
            raise Exception(r.stderr)

        print("Clone ok")

        log = subprocess.run(
            ["git", "log", "--numstat", "--pretty=format:COMMIT", "-n", "50"],
            cwd=clone_path,
            capture_output=True,
            text=True
        )

        file_metrics = {}

        for line in log.stdout.splitlines():
            if line.startswith("COMMIT"):
                continue

            parts = line.split("\t")
            if len(parts) != 3:
                continue

            added, deleted, file = parts

            if added == "-" or deleted == "-":
                continue

            added = int(added)
            deleted = int(deleted)
            total = added + deleted

            if file not in file_metrics:
                file_metrics[file] = {
                    "lines_added": 0,
                    "lines_deleted": 0,
                    "total_changes": 0,
                    "num_commits": 0
                }

            file_metrics[file]["lines_added"] += added
            file_metrics[file]["lines_deleted"] += deleted
            file_metrics[file]["total_changes"] += total
            file_metrics[file]["num_commits"] += 1

        results = []

        for file, m in file_metrics.items():
            churn = m["total_changes"] / m["num_commits"] if m["num_commits"] else 0

            df = pd.DataFrame([{
                "lines_added": m["lines_added"],
                "lines_deleted": m["lines_deleted"],
                "total_changes": m["total_changes"],
                "num_commits": m["num_commits"],
                "churn_ratio": churn
            }])

            prob = model.predict_proba(df)[0][1]
            risk = round(prob * 100, 2)

            results.append({
                "file": file,
                "risk_score": risk
            })

        results.sort(key=lambda x: x["risk_score"], reverse=True)

        collection.insert_one({
            "repo": repo_name,
            "repo_url": repo_url,
            "top_risky_files": results[:10],
            "analyzed_at": datetime.now()
        })

        return jsonify({
            "repo": repo_name,
            "top_risky_files": results[:10]
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500

    finally:
        if clone_path and os.path.exists(clone_path):
            shutil.rmtree(clone_path, ignore_errors=True)

# ---------------- HISTORY ----------------
@app.route("/history")
def history():
    data = []

    for r in collection.find().sort("analyzed_at", -1):
        data.append({
            "repo": r["repo"],
            "repo_url": r["repo_url"],
            "top_risky_files": r["top_risky_files"],
            "analyzed_at": r["analyzed_at"].strftime("%Y-%m-%d %H:%M")
        })

    return jsonify(data)

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    records = list(collection.find())

    total_repos = len(records)
    total_files = 0
    total_risk = 0

    for r in records:
        for f in r["top_risky_files"]:
            total_files += 1
            total_risk += f["risk_score"]

    avg = round(total_risk / total_files, 2) if total_files else 0

    return jsonify({
        "total_repositories": total_repos,
        "total_files_analyzed": total_files,
        "average_risk_score": avg
    })

# ---------------- SEARCH ----------------
@app.route("/search-repos")
def search_repos():
    query = request.args.get("q")

    if not query:
        return jsonify([])

    if query.startswith("https://github.com"):
        name = query.split("github.com/")[1].replace(".git", "")
        return jsonify([{
            "name": name.split("/")[-1],
            "full_name": name,
            "url": query,
            "stars": "Direct URL"
        }])

    url = f"https://api.github.com/search/repositories?q={query}&per_page=5"
    r = requests.get(url)
    items = r.json().get("items", [])

    return jsonify([
        {
            "name": repo["name"],
            "full_name": repo["full_name"],
            "url": repo["clone_url"],
            "stars": repo["stargazers_count"]
        }
        for repo in items
    ])

if __name__ == "__main__":
    app.run(debug=False)