import React, { useEffect, useState } from "react";

function History() {

  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {

    fetch("http://127.0.0.1:5000/history")
      .then(res => res.json())
      .then(data => {
        setHistory(data);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });

  }, []);

  return (

    <div style={{
      padding: "40px",
      color: "white",
      backgroundColor: "#0f172a",
      minHeight: "100vh"
    }}>

      <h1>Analysis History</h1>

      {loading && <p>Loading history...</p>}

      {history.map((item, index) => (

        <div key={index} style={{
          backgroundColor: "#1e293b",
          padding: "20px",
          marginTop: "20px",
          borderRadius: "10px"
        }}>

          <h3>{item.repo}</h3>
          <p>{item.repo_url}</p>
          <p>{item.analyzed_at}</p>

          <table style={{width:"100%", marginTop:"10px"}}>

            <thead>
              <tr>
                <th align="left">File</th>
                <th align="left">Risk %</th>
              </tr>
            </thead>

            <tbody>

              {item.top_risky_files.map((file, i) => (

                <tr key={i}>
                  <td>{file.file}</td>
                  <td style={{
                    color:
                      file.risk_score >= 70 ? "#ef4444" :
                      file.risk_score >= 40 ? "#f59e0b" :
                      "#22c55e"
                  }}>
                    {file.risk_score}%
                  </td>
                </tr>

              ))}

            </tbody>

          </table>

        </div>

      ))}

    </div>

  );
}

export default History;