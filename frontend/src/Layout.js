import React from "react";
import { Link } from "react-router-dom";

function Layout({ children }) {

  return (

    <div style={{ display: "flex", minHeight: "100vh" }}>

      {/* Sidebar */}
      <div style={{
        width: "220px",
        background: "#020617",
        padding: "20px",
        borderRight: "1px solid #1e293b"
      }}>

        <h2 style={{ color: "white", marginBottom: "30px" }}>
          CodeRisk AI
        </h2>

        <nav style={{ display: "flex", flexDirection: "column", gap: "15px" }}>

          <Link style={linkStyle} to="/">Analyzer</Link>

          <Link style={linkStyle} to="/dashboard">Dashboard</Link>

          <Link style={linkStyle} to="/history">History</Link>

        </nav>

      </div>


      {/* Main content */}
      <div style={{
        flex: 1,
        background: "#0f172a",
        padding: "40px"
      }}>

        {children}

      </div>

    </div>

  );

}

const linkStyle = {
  color: "#94a3b8",
  textDecoration: "none",
  fontSize: "16px"
};

export default Layout;