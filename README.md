# 🐝 OpenHive
**Open Environmental Intelligence for Pollinator Health**

OpenHive is an open-source and open-hardware platform for monitoring beehive and environmental conditions using low-cost sensor nodes and self-hosted infrastructure.

OpenHive is an open-source IoT platform for monitoring beehives and environmental conditions.
---

## 🚀 Overview

OpenHive provides a complete, reproducible system for:

- Monitoring beehive conditions (weight, temperature, humidity)
- Collecting and storing environmental data
- Visualizing trends via a web dashboard
- Detecting anomalies and triggering alerts

The platform is designed to be **self-hosted**, **modular**, and **vendor-independent**.

---

## 🧩 Architecture

OpenHive consists of three main layers:

### 1. Edge Layer (Hardware)
- ESP32-based sensor node
- Load cell (weight measurement)
- Temperature & humidity sensor
- Battery / solar (optional)

### 2. Data Layer
- MQTT or HTTP ingestion
- Backend API (FastAPI)
- PostgreSQL database

### 3. Application Layer
- Web dashboard (React)
- Alerts & anomaly detection
- Multi-hive monitoring

---

## 🔄 Data Flow

Sensor → MQTT/HTTP → API → Database → Dashboard → Alerts

---

## ⚙️ Features

- 📡 Real-time data collection
- 📊 Historical data visualization
- 🚨 Threshold-based alerts
- 🧠 Lightweight anomaly detection
- 🏠 Self-hosted deployment
- 🔓 Fully open-source stack

---

## 🛠️ Tech Stack

- **Hardware:** ESP32, HX711, sensors
- **Backend:** FastAPI, Python
- **Database:** PostgreSQL
- **Frontend:** React / Next.js
- **Deployment:** Docker Compose

---

## 📦 Installation (Coming Soon)

```bash
git clone https://github.com/open-ict/OpenHive
cd OpenHive
docker-compose up
