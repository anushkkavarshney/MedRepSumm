export default function Navbar() {
  const email = localStorage.getItem("user_email");

  const logout = () => {
    localStorage.clear();
    window.location.href = "/";
  };

  return (
    <div className="w-full h-16 shadow flex items-center justify-between px-6 bg-white">
      <p className="font-semibold">Dashboard</p>

      <div className="flex items-center gap-4">
        <span className="text-gray-700">{email}</span>
        <button
          onClick={logout}
          className="px-4 py-1 bg-red-600 text-white rounded-lg"
        >
          Logout
        </button>
      </div>
    </div>
  );
}
