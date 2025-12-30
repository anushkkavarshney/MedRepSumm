import React from "react";
import Sidebar from "../components/Sidebar"; // <-- import sidebar
import { Outlet } from "react-router-dom";

const Dashboard = () => {
  return (
    <div className="flex h-screen bg-gray-100">
      
      {/* LEFT FIXED SIDEBAR */}
      <Sidebar />

      {/* MAIN CONTENT AREA */}
      <main className="flex-1 p-10 overflow-y-auto">
        <Outlet /> 
        {/* Outlet loads nested routes like /dashboard/patients */}
      </main>

    </div>
  );
};

export default Dashboard;
