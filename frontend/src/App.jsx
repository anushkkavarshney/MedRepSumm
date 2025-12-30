import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Dashboard from "./pages/Dashboard";

import Home from "./pages/dashboard/Home";
import Patients from "./pages/dashboard/Patients";
import AddPatient from "./pages/dashboard/AddPatient";
import Reports from "./pages/dashboard/Reports";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        <Route path="/" element={<Login />} />
        <Route path="/signup" element={<Signup />} />

        <Route path="/dashboard" element={<Dashboard />}>
          <Route index element={<Home />} />
          <Route path="patients" element={<Patients />} />
          <Route path="add-patient" element={<AddPatient />} />
          <Route path="reports" element={<Reports />} />
        </Route>

      </Routes>
    </BrowserRouter>
  );
}

export default App;
