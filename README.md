# ACEest Fitness & Performance Platform

A modern, containerized fitness management backend system built using Flask, designed to support scalable client management, workout tracking, and automated DevOps workflows.

---

## 🚀 Overview

ACEest Fitness is a backend service that enables fitness centers to manage clients, generate workout programs, track progress, and produce reports.

This project demonstrates a complete DevOps lifecycle:

* Application development using Flask
* Automated testing with Pytest
* Containerization using Docker
* CI/CD pipelines with GitHub Actions
* Build automation with Jenkins

---

## 🧱 Architecture

The application follows a modular design:

```
app.py              → Entry point (Flask app)
config.py           → Configuration and database setup
routes/             → API route handlers
services/           → Business logic layer
tests/              → Pytest test suite
```

---

## ⚙️ Features

* User authentication (Admin role)
* Client management (add, update, retrieve)
* AI-style workout program generation
* Workout tracking and logging
* Membership status tracking
* PDF report generation
* Progress analytics (data-ready for visualization)

---

## 🛠 Getting Started

### Clone the Repository

```bash
git clone https://github.com/smdeepya/aceest-fitness.git
cd aceest-fitness
```

### Local Setup

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

The application will start on:

```
http://localhost:5000
```

---

## 🧪 Testing

The project uses **Pytest** for unit and integration testing.

### Run tests manually:

```bash
pytest
```

Tests are automatically executed in:

* GitHub Actions (CI pipeline)
* Jenkins (build validation)

---

## 🐳 Docker

The application is containerized for portability and consistency.

### Build Docker Image:

```bash
docker build -t aceest-app .
```

### Run Container:

```bash
docker run -p 5000:5000 aceest-app
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions

Located at:

```
.github/workflows/main.yml
```

Pipeline triggers on:

* Push
* Pull Requests

### Stages:

1. Install dependencies
2. Run Pytest suite
3. Build Docker image

Ensures:

* Code correctness
* Build reliability
* Environment consistency

---

## 🏗 Jenkins Integration

A Jenkins pipeline is configured using `Jenkinsfile`.

### Pipeline Stages:

1. Clone repository from GitHub
2. Install dependencies
3. Run tests (quality gate)
4. Build Docker image

Provides:

* Independent build validation
* Continuous integration support
* Production-like build environment

---

## 📦 Tech Stack

* **Backend:** Flask (Python)
* **Database:** SQLite
* **Testing:** Pytest
* **Containerization:** Docker
* **CI/CD:** GitHub Actions, Jenkins

---

## 📁 Project Structure

```
ACEest/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
│
├── routes/
├── services/
├── tests/
│
└── .github/
    └── workflows/
        └── main.yml
```

---

## 📌 Notes

* Designed for extensibility and scalability
* Clean separation between routes and business logic
* Fully automated CI/CD workflow ensures code quality

---

