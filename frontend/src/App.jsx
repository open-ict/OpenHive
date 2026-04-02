import React, { useState } from "react";

const API_URL = "http://localhost:8000/api/v1";

export default function App() {
  const [token, setToken] = useState("");
  const [deviceToken, setDeviceToken] = useState("");
  const [registerForm, setRegisterForm] = useState({
    tenant_name: "OpenICT Beekeeping",
    tenant_slug: "openict-bees",
    email: "admin@example.com",
    password: "secret123",
    full_name: "Admin User",
  });
  const [hiveName, setHiveName] = useState("Hive A");
  const [deviceSerial, setDeviceSerial] = useState("ESP32-001");
  const [hives, setHives] = useState([]);
  const [devices, setDevices] = useState([]);
  const [readings, setReadings] = useState([]);
  const [message, setMessage] = useState("");

  const headers = token
    ? { "Content-Type": "application/json", Authorization: `Bearer ${token}` }
    : { "Content-Type": "application/json" };

  async function register() {
    const res = await fetch(`${API_URL}/auth/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(registerForm),
    });
    const data = await res.json();
    if (data.access_token) {
      setToken(data.access_token);
      setMessage("Registered successfully");
    } else {
      setMessage(data.detail || "Registration failed");
    }
  }

  async function login() {
    const res = await fetch(`${API_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: registerForm.email,
        password: registerForm.password,
      }),
    });
    const data = await res.json();
    if (data.access_token) {
      setToken(data.access_token);
      setMessage("Logged in");
    } else {
      setMessage(data.detail || "Login failed");
    }
  }

  async function createHive() {
    const res = await fetch(`${API_URL}/hives`, {
      method: "POST",
      headers,
      body: JSON.stringify({ name: hiveName, location_name: "Santorini" }),
    });
    const data = await res.json();
    if (data.id) {
      setMessage("Hive created");
      loadHives();
    } else {
      setMessage(data.detail || "Hive creation failed");
    }
  }

  async function createDevice() {
    if (!hives.length) {
      setMessage("Create a hive first");
      return;
    }
    const res = await fetch(`${API_URL}/devices`, {
      method: "POST",
      headers,
      body: JSON.stringify({ serial_number: deviceSerial, hive_id: hives[0].id }),
    });
    const data = await res.json();
    if (data.id) {
      setDeviceToken(data.device_token);
      setMessage("Device created");
      loadDevices();
    } else {
      setMessage(data.detail || "Device creation failed");
    }
  }

  async function ingestDemo() {
    if (!deviceToken) {
      setMessage("Create a device first");
      return;
    }
    const res = await fetch(`${API_URL}/ingest`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Device-Token": deviceToken,
      },
      body: JSON.stringify({
        temperature: 31.4,
        humidity: 58.1,
        weight: 24.8,
        battery: 92,
      }),
    });
    const data = await res.json();
    if (data.status === "ok") {
      setMessage("Reading ingested");
      loadReadings();
    } else {
      setMessage("Ingest failed");
    }
  }

  async function loadHives() {
    const res = await fetch(`${API_URL}/hives`, { headers });
    const data = await res.json();
    setHives(Array.isArray(data) ? data : []);
  }

  async function loadDevices() {
    const res = await fetch(`${API_URL}/devices`, { headers });
    const data = await res.json();
    setDevices(Array.isArray(data) ? data : []);
  }

  async function loadReadings() {
    const res = await fetch(`${API_URL}/readings`, { headers });
    const data = await res.json();
    setReadings(Array.isArray(data) ? data : []);
  }

  return (
    <div className="container">
      <h1>OpenHive Production Starter</h1>
      <p className="sub">FastAPI + PostgreSQL + JWT + React</p>
      <div className="message">{message}</div>

      <section className="card">
        <h2>1. Register / Login</h2>
        <input value={registerForm.tenant_name} onChange={(e)=>setRegisterForm({...registerForm, tenant_name:e.target.value})} placeholder="Tenant name" />
        <input value={registerForm.tenant_slug} onChange={(e)=>setRegisterForm({...registerForm, tenant_slug:e.target.value})} placeholder="Tenant slug" />
        <input value={registerForm.email} onChange={(e)=>setRegisterForm({...registerForm, email:e.target.value})} placeholder="Email" />
        <input value={registerForm.password} onChange={(e)=>setRegisterForm({...registerForm, password:e.target.value})} placeholder="Password" type="password" />
        <div className="row">
          <button onClick={register}>Register</button>
          <button onClick={login}>Login</button>
        </div>
        <textarea value={token} readOnly rows={4} placeholder="JWT token appears here" />
      </section>

      <section className="grid">
        <div className="card">
          <h2>2. Hives</h2>
          <input value={hiveName} onChange={(e)=>setHiveName(e.target.value)} placeholder="Hive name" />
          <div className="row">
            <button onClick={createHive}>Create Hive</button>
            <button onClick={loadHives}>Refresh</button>
          </div>
          <pre>{JSON.stringify(hives, null, 2)}</pre>
        </div>

        <div className="card">
          <h2>3. Devices</h2>
          <input value={deviceSerial} onChange={(e)=>setDeviceSerial(e.target.value)} placeholder="Serial number" />
          <div className="row">
            <button onClick={createDevice}>Create Device</button>
            <button onClick={loadDevices}>Refresh</button>
          </div>
          <pre>{JSON.stringify(devices, null, 2)}</pre>
          <textarea value={deviceToken} readOnly rows={3} placeholder="Device token appears here" />
        </div>
      </section>

      <section className="card">
        <h2>4. Ingest + Readings</h2>
        <div className="row">
          <button onClick={ingestDemo}>Ingest Demo Reading</button>
          <button onClick={loadReadings}>Refresh Readings</button>
        </div>
        <pre>{JSON.stringify(readings, null, 2)}</pre>
      </section>
    </div>
  );
}
