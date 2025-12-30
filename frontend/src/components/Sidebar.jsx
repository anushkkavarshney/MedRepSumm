import { Link, useLocation } from "react-router-dom";

export default function Sidebar() {
  const { pathname } = useLocation();

  const menuItems = [
    { name: "Dashboard", path: "/dashboard" },
    { name: "Patients", path: "/dashboard/patients" },
    { name: "Add Patient", path: "/dashboard/add-patient" },
    { name: "Reports", path: "/dashboard/reports" },
  ];

  return (
    <div className="w-64 h-screen bg-purple-900 text-white flex flex-col p-6">
      <h1 className="text-2xl font-bold mb-8">MedSummarizer</h1>

      <nav className="space-y-4">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`block px-4 py-2 rounded-lg ${
              pathname === item.path ? "bg-purple-700" : "hover:bg-purple-800"
            }`}
          >
            {item.name}
          </Link>
        ))}
      </nav>
    </div>
  );
}
