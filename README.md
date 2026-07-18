# 🚀 Flask DevOps Project

> A production-style end-to-end DevOps project demonstrating CI/CD, containerization, security scanning, Kubernetes deployment, and cloud hosting on AWS EC2.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-red)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5)
![AWS](https://img.shields.io/badge/AWS-EC2-orange)

---

# 📌 Project Overview

This project demonstrates how a Python Flask application can be developed, tested, containerized, scanned, and deployed using modern DevOps practices.

The objective is to simulate a real-world production deployment pipeline that includes automated testing, Docker image creation, code quality analysis, security scanning, Kubernetes deployment, and cloud hosting on AWS EC2.

This project is being built phase-by-phase to showcase practical DevOps skills.

---

# 🏗️ Project Architecture


Developer
     │
     ▼
 GitHub Repository
     │
     ▼
 GitHub Webhook
     │
     ▼
 Jenkins Pipeline
 ├── Checkout Source Code
 ├── Install Dependencies
 ├── Run Unit Tests
 ├── SonarQube Analysis
 ├── Build Docker Image
 ├── Trivy Security Scan
 ├── Push Image to Docker Hub
     │
     ▼
 Kubernetes Cluster
     │
     ▼
 Helm Deployment
     │
     ▼
 Flask Application


---

# 🛠️ Technology Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| Framework | Flask |
| Testing | Pytest |
| Version Control | Git & GitHub |
| CI/CD | Jenkins |
| Containerization | Docker |
| Image Registry | Docker Hub |
| Code Quality | SonarQube |
| Security Scanning | Trivy |
| Container Orchestration | Kubernetes |
| Package Manager | Helm |
| Cloud Platform | AWS EC2 |
| Monitoring | Prometheus & Grafana (Upcoming) |

---

# 📂 Project Structure


flask-devops-project/
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   └── logger.py
│
├── tests/
│   └── test_app.py
│
├── docs/
│
├── scripts/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── Dockerfile (Coming Soon)


---

# ✨ Features

- REST API using Flask
- Health Check Endpoint
- Version Endpoint
- Environment Variable Configuration
- Application Logging
- Unit Testing using Pytest
- Production-ready Project Structure
- Docker Containerization
- CI/CD Pipeline
- Kubernetes Deployment
- Helm Chart
- Security Scanning
- AWS EC2 Deployment

---

# 🌐 API Endpoints

## Home


GET /


Response

json
{
  "message": "Welcome to Flask DevOps Project"
}


---

## Health Check


GET /health


Response

json
{
  "status": "UP"
}


---

## Version


GET /version


Response

json
{
  "version": "1.0.0",
  "environment": "development"
}


---

# ⚙️ Local Setup

## Clone Repository

bash
git clone https://github.com/<your-github-username>/flask-devops-project.git


---

## Move into Project

bash
cd flask-devops-project


---

## Create Virtual Environment

bash
python3 -m venv venv


---

## Activate Virtual Environment

Linux

bash
source venv/bin/activate


Windows

cmd
venv\Scripts\activate


---

## Install Dependencies

bash
pip install -r requirements.txt


---

## Run Application

bash
python app/app.py


---

# 🧪 Run Unit Tests

bash
pytest -v


---

# 📋 Environment Variables

Create a .env file.

Example:

properties
APP_NAME=Flask DevOps Project
APP_VERSION=1.0.0
ENVIRONMENT=development
HOST=0.0.0.0
PORT=5000


---

# 📦 Upcoming DevOps Pipeline

- Jenkins CI Pipeline
- Docker Image Build
- SonarQube Code Analysis
- Trivy Image Scan
- Docker Hub Push
- Kubernetes Deployment
- Helm Deployment
- Prometheus Monitoring
- Grafana Dashboard

---

# 🗺️ Development Roadmap

## ✅ Phase 0
- AWS EC2 Setup

## ✅ Phase 1
- Flask Application
- Environment Variables
- Logging
- Unit Testing

## ⏳ Phase 2
- Docker

## ⏳ Phase 3
- GitHub Workflow

## ⏳ Phase 4
- Jenkins CI/CD

## ⏳ Phase 5
- SonarQube

## ⏳ Phase 6
- Trivy Security Scan

## ⏳ Phase 7
- Docker Hub

## ⏳ Phase 8
- Kubernetes

## ⏳ Phase 9
- Helm

## ⏳ Phase 10
- Prometheus & Grafana

---

# 📚 Skills Demonstrated

- Python
- Flask
- Linux
- Git
- GitHub
- Docker
- Jenkins
- Kubernetes
- Helm
- AWS EC2
- DevOps CI/CD
- Infrastructure Automation
- Security Scanning
- Monitoring

---

# 🎯 Project Goals

- Learn modern DevOps practices
- Build production-ready applications
- Automate software delivery
- Deploy applications on Kubernetes
- Gain hands-on AWS experience
- Build a strong DevOps portfolio

---

# 👨‍💻 Author

*Tippu Swamy*

Software Test Automation Engineer transitioning into DevOps Engineering.

GitHub: https://github.com/<your-github-username>

LinkedIn: https://linkedin.com/in/<your-linkedin-profile>

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
