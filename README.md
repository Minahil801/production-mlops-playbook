# Production MLOps Playbook 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Target-326CE5.svg)](https://kubernetes.io/)
[![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF.svg)](https://github.com/features/actions)

> **A hands-on, progressive curriculum of battle-tested MLOps engineering blueprints.**  
> Moving beyond toy notebooks to solve real-world problems: **concurrency, CPU starvation, containerization, experiment tracking, observability, and automated scaling.**

---

## 🧭 Curriculum & Hands-on Labs

Each lab in this playbook is self-contained with its own code, architecture diagrams, benchmark reports, and step-by-step student guides.

| Lab | Topic | Focus Area | Status |
| :---: | :--- | :--- | :---: |
| **[01](./01-serving-concurrency-fastapi)** | **High-Throughput ML Serving & Concurrency** | Thread pool CPU isolation, async event loop starvation, P50/P95/P99 latency benchmarks under 100 concurrent requests |  **Completed** |
| **[02](./02-containerization-docker)** | **Advanced ML Containerization & Optimization** | Multi-stage Docker builds, dependency pruning, layer caching, non-root user security, and **70%+ image footprint reduction** |  **Completed** |
| **[03](./03-automated-testing-ci-github-actions)** | **Automated Testing, Linting Harnesses & CI Gates** | GitHub Actions, in-memory Pytest on ML endpoints, Ruff linting harness, and branch protection merge gates |  **Completed** |
| **04** | **Experiment Tracking & Model Registry** | MLflow tracking server, parameter/metric logging, model staging, and lineage | 📅 *Planned* |
| **05** | **Automated Pipeline Orchestration** | Data ingestion, validation, and reproducible training pipelines with Prefect | 📅 *Planned* |
| **06** | **Production Monitoring & Data Drift** | Evidently AI, Prometheus metrics exporter, detecting feature distribution shift | 📅 *Planned* |
| **07** | **Kubernetes Deployment & Autoscaling** | K8s Deployments, Services, and Horizontal Pod Autoscaling (HPA) under load | 📅 *Planned* |

---

## 📂 Repository Structure

```text
production-mlops-playbook/
│
├── README.md                                  # You are here (Playbook overview & roadmap)
├── .gitignore                                 # Global Python / OS ignore rules
│
├── 01-serving-concurrency-fastapi/            # 📍 Lab 01: Serving & Concurrency
│   ├── README.md                              # Detailed lab guide & latency analysis
│   ├── app.py                                 # FastAPI app with ThreadPoolExecutor
│   ├── train_model.py                         # Model training & joblib serialization
│   ├── load_test.py                           # Async stress test (100 simultaneous requests)
│   ├── model.joblib                           # Serialized model artifact
│   └── requirements.txt                       # Minimal lab dependencies
│
├── 02-containerization-docker/                # 📍 Lab 02: Advanced Containerization
│   ├── README.md                              # Complete guide (multi-stage, pruning, caching)
│   ├── Dockerfile                             # Production multi-stage Dockerfile
│   ├── Dockerfile.multistage                  # Advanced multi-stage Dockerfile
│   ├── Dockerfile.naive                       # Bloated single-stage baseline (~1.2 GB)
│   ├── Dockerfile.minimal                     # Stage 1: Barebones 5-directive mental model
│   ├── requirements.txt                       # Pruned production inference dependencies
│   ├── requirements-bloated.txt               # Unpruned baseline dependencies (dev/notebook)
│   ├── verify_reduction.py                    # Automated 70%+ footprint reduction verifier
│   ├── test_container.py                      # Integration health & inference test
│   ├── app.py                                 # Serving API with thread pool concurrency
│   ├── train_model.py                         # Model training script
│   └── .dockerignore                          # Build context exclusion rules
│
├── 03-automated-testing-ci-github-actions/    # 📍 Lab 03: Automated Testing & CI Gates
│   ├── README.md                              # Complete lab guide & break-and-fix challenge
│   ├── CORE_CONCEPTS.md                       # Beginner-friendly guide: Linting, Unit Testing & CI
│   ├── app.py                                 # Production FastAPI serving microservice
│   ├── train_model.py                         # Scikit-Learn training script (StandardScaler + RF)
│   ├── test_app.py                            # Pytest suite with FastAPI TestClient
│   ├── requirements.txt                       # Minimal pinned dependencies (pytest, ruff, etc.)
│   ├── .gitignore                             # Lab ignore rules
│   └── .github/
│       └── workflows/
│           └── ci.yml                         # Standalone lab CI workflow
│
└── ...
```

---

## 🛠️ General Prerequisites for Students

To work through any of the labs in this repository, you should have the following installed on your machine:

1. **Python 3.10+**: Download from [python.org](https://www.python.org/downloads/) (*Ensure "Add Python to PATH" is checked on Windows*).
2. **Visual Studio Code**: Download from [code.visualstudio.com](https://code.visualstudio.com/).
   - Install the **Python** extension by Microsoft.
3. **Git**: Download from [git-scm.com](https://git-scm.com/).
4. **Docker Desktop** *(Mandatory starting from Lab 02)*: Download from [docker.com](https://www.docker.com/products/docker-desktop/).
   - **Why it's needed**: Linux containers require a Linux kernel. On Windows/macOS, Docker Desktop runs the background engine (daemon via WSL 2) needed to build images and run containers. **It must be open and running** before executing any `docker` commands in your terminal.

---

## 🚀 Quickstart: Running Your First Lab

To dive right into **Lab 01 (High-Throughput ML Serving & Concurrency)**:

```bash
# 1. Clone this repository
git clone https://github.com/shoaib1760/production-mlops-playbook.git
cd production-mlops-playbook/01-serving-concurrency-fastapi

# 2. Follow the detailed step-by-step instructions in the Lab 01 README
```
👉 **Go directly to the [Lab 01 Guide](./01-serving-concurrency-fastapi/README.md)**.

---

## 👨‍💻 Author

- **Shoaib Abid(Senior AI/ML Engineer at Ibex)** - [@shoaib1760](https://github.com/shoaib1760)

---

## 📜 License

This repository is distributed under the MIT License. Feel free to use, adapt, and share it for your own learning and teaching.
