cd D:\tc_mini_project\student_devops

@'
# Student Management System — Automated End-to-End DevOps Pipeline

A containerized Python Flask web application demonstrating an automated end-to-end **CI/CD and Monitoring DevOps pipeline** using GitHub Actions, Docker, Render, and UptimeRobot.

## Live Deployment
- **Web Application:** https://student-devops-pipeline.onrender.com
- **Students API (JSON):** https://student-devops-pipeline.onrender.com/students
- **Health Check Endpoint:** https://student-devops-pipeline.onrender.com/health

## Tech Stack
- **Backend:** Python 3.12, Flask, Gunicorn
- **Testing:** Pytest
- **Version Control & CI:** Git, GitHub, GitHub Actions (`.github/workflows/ci-cd.yml`)
- **Containerization:** Docker (`python:3.12-slim`)
- **Cloud Hosting (CD):** Render Web Service
- **Monitoring:** UptimeRobot (`/health` polled every 5 minutes)

## Pipeline Architecture
```text
Local Workspace (Flask + Pytest)
        │
        ▼  git push (main)
GitHub Repository (adithya01835/student-devops-pipeline)
        │
        ├──► GitHub Actions (CI): Checkout → Install Dependencies → Pytest → Docker Build
        │
        └──► Render Cloud (CD): Pull Commit → Build Dockerfile → Deploy Gunicorn Container
                                                                        │
                                                                        ▼  HTTP GET /health
                                                              UptimeRobot Monitoring
