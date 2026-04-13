import React, { useState } from "react";

function Analyzer() {

  const [query, setQuery] = useState("");
  const [repos, setRepos] = useState([]);
  const [loading, setLoading] = useState(false);      // search loading
  const [analyzing, setAnalyzing] = useState(false);  // analyze loading
  const [selectedRepo, setSelectedRepo] = useState(null);

  // ---------------- SEARCH ----------------
  const searchRepos = async () => {

    if (!query) return;

    try {
      setLoading(true);
      setRepos([]);

      const response = await fetch(
        `http://127.0.0.1:5000/search-repos?q=${query}`
      );

      if (!response.ok) {
        throw new Error("Backend not responding");
      }

      const data = await response.json();
      setRepos(data);

    } catch (error) {
      console.error(error);
      alert("Search failed. Make sure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  // ---------------- ANALYZE ----------------
  const analyzeRepo = async (repoUrl, repoName) => {

    if (!repoUrl) {
      alert("Repository URL missing");
      return;
    }

    if (analyzing) return;

    try {

      setAnalyzing(true);
      setSelectedRepo(repoName);

      const res = await fetch("http://127.0.0.1:5000/analyze-repo", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ repo_url: repoUrl })
      });

      const data = await res.json();

      if (!res.ok) {
        alert(data.error || "Analysis failed");
      } else {
        window.location.href = "/history";
      }

    } catch (err) {
      alert("Backend not reachable");
    }

    setAnalyzing(false);
  };

  return (

    <div style={{
      minHeight: "100vh",
      background: "#020617",
      color: "white",
      padding: "40px",
      fontFamily: "Arial"
    }}>

      <h1>AI Code Risk Analyzer</h1>

      {/* SEARCH SECTION */}
      <div style={{ marginTop: "20px" }}>

        <input
          type="text"
          placeholder="Search GitHub projects (example: react)"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          style={{
            padding: "12px",
            width: "400px",
            borderRadius: "6px",
            border: "none",
            marginRight: "10px"
          }}
        />

        <button
          onClick={searchRepos}
          disabled={loading}
          style={{
            backgroundColor: loading ? "#555" : "#2563eb",
            cursor: loading ? "not-allowed" : "pointer",
            padding: "12px 16px",
            border: "none",
            borderRadius: "6px",
            color: "white",
            transition: "0.3s"
          }}
        >
          {loading ? "Searching..." : "Search"}
        </button>

      </div>

      {/* SEARCH LOADING TEXT */}
      {loading && (
        <p style={{ marginTop: "20px" }}>
          Searching GitHub repositories...
        </p>
      )}

      {/* REPO LIST */}
      <div style={{ marginTop: "20px" }}>

        {repos.map((repo, index) => (

          <div
            key={index}
            style={{
              background: "#0f172a",
              padding: "15px",
              marginTop: "10px",
              borderRadius: "10px",
              width: "600px"
            }}
          >

            <h3>{repo.full_name}</h3>
            <p>⭐ {repo.stars} stars</p>

            <button
              onClick={() => analyzeRepo(repo.url, repo.name)}
              disabled={analyzing}
              style={{
                backgroundColor: analyzing ? "#555" : "#22c55e",
                border: "none",
                padding: "10px 16px",
                color: "white",
                borderRadius: "6px",
                cursor: analyzing ? "not-allowed" : "pointer",
                opacity: analyzing ? 0.7 : 1,
                transition: "0.3s"
              }}
            >
              {analyzing && selectedRepo === repo.name && (
                <span style={spinnerStyle}></span>
              )}
              {analyzing && selectedRepo === repo.name
                ? "Analyzing..."
                : "Analyze"}
            </button>

          </div>

        ))}

      </div>

      {/* ANALYSIS MESSAGE */}
      {analyzing && (
        <p style={{ marginTop: "20px" }}>
          Running ML analysis on {selectedRepo}...
        </p>
      )}

    </div>
  );
}

const spinnerStyle = {
  border: "3px solid #f3f3f3",
  borderTop: "3px solid #22c55e",
  borderRadius: "50%",
  width: "16px",
  height: "16px",
  animation: "spin 1s linear infinite",
  display: "inline-block",
  marginRight: "6px"
};

export default Analyzer;