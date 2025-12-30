import React, { useState } from "react";
import { googleLogin } from "../firebase";
import { Link } from "react-router-dom";

const Login = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  // NORMAL LOGIN HANDLER
  const handleLogin = async (e) => {
    e.preventDefault();

    try {
      const res = await fetch("http://127.0.0.1:8000/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await res.json();

      if (!res.ok) {
        alert(data.detail);
        return;
      }

      localStorage.setItem("token", data.access_token);
      alert("Logged in successfully!");
    } catch (err) {
      console.log(err);
      alert("Server error");
    }
  };

  // GOOGLE LOGIN HANDLER
  const handleGoogle = async () => {
    const user = await googleLogin();
    if (!user) return alert("Google login failed");

    // send google user to backend
    const res = await fetch("http://127.0.0.1:8000/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: user.email,
        full_name: user.full_name,
        password: user.google_uid, // we store UID as password pseudo
      }),
    });

    // Even if user exists → backend will ignore duplicates
    const loginRes = await fetch("http://127.0.0.1:8000/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: user.email,
        password: user.google_uid,
      }),
    });

    const data = await loginRes.json();
    localStorage.setItem("token", data.access_token);
    alert("Google Login Successful!");
  };

  return (
    <div className="flex min-h-screen">
      {/* LEFT SECTION */}
      <div className="flex flex-col justify-center w-1/2 px-12 bg-white">
        <div className="max-w-md w-full mx-auto">
          <div className="flex flex-col items-center mb-8">
            <h2 className="mt-6 text-2xl font-bold">Welcome Back</h2>
            <p className="text-gray-600">Sign in to your account</p>
          </div>

          <form onSubmit={handleLogin} className="space-y-5">
            <div>
              <label className="block text-sm mb-1">Email</label>
              <input
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                type="email"
                placeholder="Enter your email"
                className="w-full px-4 py-2 border rounded-lg focus:ring focus:ring-gray-300"
              />
            </div>

            <div>
              <label className="block text-sm mb-1">Password</label>
              <input
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                type="password"
                placeholder="Enter your password"
                className="w-full px-4 py-2 border rounded-lg focus:ring focus:ring-gray-300"
              />
            </div>

            <button className="w-full py-2 bg-purple-700 text-white rounded-lg">
              Sign in
            </button>
          </form>

          {/* Divider */}
          <div className="flex items-center my-6">
            <div className="flex-1 border-t"></div>
            <p className="px-3 text-gray-500 text-sm">or continue with</p>
            <div className="flex-1 border-t"></div>
          </div>

          {/* GOOGLE BUTTON */}
          <button
            onClick={handleGoogle}
            className="w-full py-2 border rounded-lg hover:bg-gray-100"
          >
            Sign in with Google
          </button>

          {/* Sign up */}
          <p className="text-sm text-center mt-6">
            Don’t have an account?{" "}
            <Link to="/signup" className="text-blue-600 hover:underline">
              Sign up
            </Link>
          </p>
        </div>
      </div>

      {/* RIGHT SECTION */}
      <div className="hidden md:flex flex-col justify-center items-center w-1/2 bg-purple-900 text-white">
        <h2 className="text-4xl font-bold mb-4">Welcome to MedSummarizer</h2>
        <p className="text-gray-300 max-w-md text-center">
          AI-powered smart medical report summarization & patient tracking.
        </p>
      </div>
    </div>
  );
};

export default Login;
