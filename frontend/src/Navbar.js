import React from "react";
import { Link } from "react-router-dom";

function Navbar() {

  return (

    <div style={{
      background:"#020617",
      padding:"15px",
      display:"flex",
      gap:"20px",
      borderBottom:"1px solid #1e293b"
    }}>

      <Link to="/" style={{color:"white", textDecoration:"none"}}>
        Analyzer
      </Link>

      <Link to="/dashboard" style={{color:"white", textDecoration:"none"}}>
        Dashboard
      </Link>

      <Link to="/history" style={{color:"white", textDecoration:"none"}}>
        History
      </Link>

    </div>

  );

}

export default Navbar;