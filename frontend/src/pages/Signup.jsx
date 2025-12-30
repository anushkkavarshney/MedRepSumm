import React, { useState } from "react";
import { googleLogin } from "../firebase";
import { useNavigate } from "react-router-dom";

const Signup = () => {
  const [email, setEmail] = useState("");
  const [fullName, setFullName] = useState("");
  const [password, setPassword] = useState("");

  const navigate = useNavigate();

  // NORMAL SIGNUP
  const handleSignup = async (e) => {
    e.preventDefault();

    try {
      const res = await fetch("http://127.0.0.1:8000/auth/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, full_name: fullName, password }),
      });

      const data = await res.json();
      if (!res.ok) return alert(data.detail);

      alert("Signup successful!");
      navigate("/"); // redirect to login
    } catch (err) {
      console.log(err);
      alert("Server error");
    }
  };

  // GOOGLE SIGN UP
  const handleGoogleSignup = async () => {
    const user = await googleLogin();
    if (!user) return;

    await fetch("http://127.0.0.1:8000/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: user.email,
        full_name: user.full_name,
        password: user.google_uid,
      }),
    });

    alert("Google signup successful!");
    navigate("/");
  };

  return (
    <div className="flex min-h-screen">
      <div className="flex flex-col justify-center w-1/2 px-12 bg-white">
        <div className="max-w-md mx-auto">

          <h2 className="text-2xl font-bold mb-2">Create Your Account</h2>
          <p className="text-gray-600 mb-6">Sign up to continue</p>

          <form onSubmit={handleSignup} className="space-y-5">

            <div>
              <label className="block text-sm mb-1">Full Name</label>
              <input
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                required
                type="text"
                placeholder="Enter full name"
                className="w-full px-4 py-2 border rounded-lg"
              />
            </div>

            <div>
              <label className="block text-sm mb-1">Email</label>
              <input
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                type="email"
                placeholder="Enter email"
                className="w-full px-4 py-2 border rounded-lg"
              />
            </div>

            <div>
              <label className="block text-sm mb-1">Password</label>
              <input
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                type="password"
                placeholder="Enter password"
                className="w-full px-4 py-2 border rounded-lg"
              />
            </div>

            <button className="w-full py-2 bg-purple-700 text-white rounded-lg">
              Sign Up
            </button>
          </form>

          {/* Divider */}
          <div className="flex items-center my-6">
            <div className="flex-1 border-t" />
            <p className="px-3 text-gray-500 text-sm">or continue with</p>
            <div className="flex-1 border-t" />
          </div>

          {/* GOOGLE BUTTON */}
          <button
            onClick={handleGoogleSignup}
            className="w-full py-2 border rounded-lg hover:bg-gray-100"
          >
            Sign up with Google
          </button>

          {/* LOG IN LINK */}
          <p className="text-center text-sm mt-6">
            Already have an account?{" "}
            <span
              className="text-blue-600 cursor-pointer hover:underline"
              onClick={() => navigate("/")}
            >
              Log in
            </span>
          </p>
        </div>
      </div>

      {/* RIGHT SECTION */}
      <div className="hidden md:flex flex-col justify-center items-center w-1/2 bg-purple-900 text-white">
        <h2 className="text-4xl font-bold mb-4">Join MedSummarizer</h2>
        <p className="text-gray-300 max-w-md text-center">
          AI-powered smart medical report summarization & patient tracking.
        </p>
      </div>
    </div>
  );
};

export default Signup;
