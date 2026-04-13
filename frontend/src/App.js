import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Analyzer from "./Analyzer";
import History from "./History";
import Dashboard from "./Dashboard";
import Layout from "./Layout";

function App() {

  return (

    <BrowserRouter>

      <Layout>

        <Routes>

          <Route path="/" element={<Analyzer />} />

          <Route path="/dashboard" element={<Dashboard />} />

          <Route path="/history" element={<History />} />

        </Routes>

      </Layout>

    </BrowserRouter>

  );

}

export default App;