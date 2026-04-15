# 🚀 DevOps Monitoring Dashboard

![Python](https://img.shields.io/badge/Python-3.9-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black?logo=flask)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue?logo=docker)
![AWS](https://img.shields.io/badge/AWS-EC2-orange?logo=amazon-aws)
![Status](https://img.shields.io/badge/Status-Live-success)

---

## 🌍 Live Demo

👉 http://16.171.174.4:5000

---

## 📌 Project Overview

This project is a **DevOps Monitoring Dashboard** that displays real-time system metrics such as:

- ⚡ CPU Usage
- 🧠 Memory Usage
- 🔁 Request Count
- ⏱️ Application Uptime

The application is built using **Flask**, containerized with **Docker**, and deployed on **AWS EC2**.

---

## 🏗️ Architecture
User (Browser)
↓
AWS EC2 Instance
↓
Docker Container
↓
Flask Application
↓
System Metrics (psutil)

---

## ⚙️ Tech Stack

- 🐍 Python (Flask)
- 📦 Docker
- ☁️ AWS EC2
- 📊 Chart.js (Frontend)
- 📈 psutil (System Metrics)

---

## 🖥️ Screenshots

### 🔹 Dashboard
![Dashboard](screenshots/dashboard.png)

### 🔹 Docker Running
![Docker](screenshots/docker.png)

### 🔹 AWS EC2
![AWS](screenshots/aws.png)

---

## 🚀 Getting Started

### 🔹 Clone Repository

```bash
git clone https://github.com/your-username/devops-dashboard.git
cd devops-dashboard
🔹 Run Locally
python app.py

Open:

http://localhost:5000
🔹 Run with Docker
docker build -t devops-app .
docker run -d -p 5000:5000 devops-app
🔹 Deploy on AWS EC2
Launch EC2 instance
Install Docker
Copy project
Run container
docker run -d -p 5000:5000 devops-app
🔐 AWS Configuration
Open port 5000 in Security Group
Allow inbound traffic:
Custom TCP → Port 5000 → 0.0.0.0/0
📈 Features
Real-time monitoring dashboard
Lightweight Flask backend
Containerized deployment
Cloud-hosted application
Interactive UI with charts
🧠 Learnings
Docker containerization
AWS EC2 deployment
Debugging real-world issues
Networking & Security Groups
Monitoring system metrics
🚀 Future Improvements
CI/CD Pipeline (GitHub Actions)
Nginx Reverse Proxy
Kubernetes Deployment
Prometheus + Grafana Monitoring
Custom Domain + HTTPS
👨‍💻 Author

Mohsin

LinkedIn: https://www.linkedin.com/in/mohsinmulla17/
GitHub: https://github.com/your-username
