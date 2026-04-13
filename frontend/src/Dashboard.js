import React, { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid
} from "recharts";

function Dashboard() {

  const [stats, setStats] = useState(null);
  const [chartData, setChartData] = useState([]);

  useEffect(() => {

    fetch("http://127.0.0.1:5000/history")
      .then(res => res.json())
      .then(data => {

        if (data.length === 0) return;

        const latest = data[data.length - 1];

        setStats({
          totalRepos: data.length,
          totalFiles: latest.top_risky_files.length,
          lastRepo: latest.repo
        });

        setChartData(latest.top_risky_files);

      });

  }, []);

  if (!stats) return <div style={{color:"white"}}>Loading...</div>;

  return (

    <div style={{
      padding:"40px",
      background:"#0f172a",
      minHeight:"100vh",
      color:"white"
    }}>

      <h1>Dashboard</h1>

      <div style={{
        display:"flex",
        gap:"20px",
        marginBottom:"40px"
      }}>

        <div style={boxStyle}>
          <h3>Total Repositories</h3>
          <h1>{stats.totalRepos}</h1>
        </div>

        <div style={boxStyle}>
          <h3>Total Risky Files</h3>
          <h1>{stats.totalFiles}</h1>
        </div>

        <div style={boxStyle}>
          <h3>Last Analyzed Repo</h3>
          <h1>{stats.lastRepo}</h1>
        </div>

      </div>

      <h2>Risk Distribution Chart</h2>

      <ResponsiveContainer width="100%" height={400}>

        <BarChart data={chartData}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="file" hide />

          <YAxis />

          <Tooltip />

          <Bar
            dataKey="risk_score"
            fill="#ef4444"
          />

        </BarChart>

      </ResponsiveContainer>

    </div>

  );

}

const boxStyle = {
  background: "#020617",
  padding: "25px",
  borderRadius: "12px",
  width: "260px",
  border: "1px solid #1e293b",
  boxShadow: "0 0 0 1px rgba(255,255,255,0.02)"
};

export default Dashboard;