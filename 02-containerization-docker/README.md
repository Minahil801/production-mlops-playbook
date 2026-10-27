# Lab 02: Production & Advanced ML Containerization with Docker 🐳

[![Docker](https://img.shields.io/badge/Docker-20.10%2B-2496ED.svg)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Optimization](https://img.shields.io/badge/Image%20Footprint%20Reduction-70%25%2B-brightgreen.svg)]()
[![Security](https://img.shields.io/badge/Security-Non--Root%20User-success.svg)]()
[![MLOps](https://img.shields.io/badge/MLOps-Level%202%20Packaging-purple.svg)]()

> **Audience**: AI Engineers, ML Engineers, Students & Infrastructure Beginners  
> **Core Focus**: **From Zero to Production ML Packaging**  
> Understanding Docker fundamentals, progressing through minimal single-stage containers to **production multi-stage builds**, dependency pruning, advanced layer caching, non-root security, and reducing ML image footprint by **70%+**.

---

## 📑 Table of Contents
1. [Docker 101: Fundamentals for Beginners](#1-docker-101-fundamentals-for-beginners)
   - [What is Docker?](#what-is-docker)
   - [The "It Works on My Machine" Problem in ML](#the-it-works-on-my-machine-problem-in-ml)
   - [The 3 Core Primitives: Dockerfile, Image & Container](#the-3-core-primitives-dockerfile-image--container)
   - [Docker Containers vs Virtual Machines](#docker-containers-vs-virtual-machines)
   - [Why Docker Desktop is Needed on Windows & Mac](#why-docker-desktop-is-needed-on-windows--mac)
2. [Critical Container Networking & Execution Rules](#2-critical-container-networking--execution-rules)
   - [The `0.0.0.0` vs `127.0.0.1` Rule](#the-0000-vs-127001-rule)
   - [Port Mapping Explained (`-p 8000:8000`)](#port-mapping-explained--p-80008000)
   - [Foreground vs Detached Mode (`-d`)](#foreground-vs-detached-mode--d)
3. [The 3-Level Dockerfile Build-Up in this Lab](#3-the-3-level-dockerfile-build-up-in-this-lab)
   - [Level 1: The Minimal Dockerfile (`Dockerfile.minimal`)](#level-1-the-minimal-dockerfile-dockerfileminimal)
   - [Level 2: The Bloated Reality in ML (`Dockerfile.naive`)](#level-2-the-bloated-reality-in-ml-dockerfilenaive)
   - [Level 3: Production Multi-Stage Optimized (`Dockerfile.multistage` / `Dockerfile`)](#level-3-production-multi-stage-optimized-dockerfilemultistage--dockerfile)
4. [The 3 Advanced MLOps Optimization Concepts](#4-the-3-advanced-mlops-optimization-concepts)
   - [Concept 1: Multi-Stage Docker Builds](#concept-1-multi-stage-docker-builds)
   - [Concept 2: Dependency Pruning](#concept-2-dependency-pruning)
   - [Concept 3: Layer Caching & Volatility Ordering](#concept-3-layer-caching--volatility-ordering)
5. [Step-by-Step Hands-on Guide](#5-step-by-step-hands-on-guide)
   - [Prerequisite: Verify Docker Engine is Running](#prerequisite-verify-docker-engine-is-running)
   - [Step 1: Build the Bloated Baseline Image](#step-1-build-the-bloated-baseline-image)
   - [Step 2: Build the Multi-Stage Optimized Image](#step-2-build-the-multi-stage-optimized-image)
   - [Step 3: Run the 70%+ Footprint Reduction Verification](#step-3-run-the-70-footprint-reduction-verification)
   - [Step 4: Launch the Production Container](#step-4-launch-the-production-container)
   - [Step 5: Test the Container (Health & Prediction)](#step-5-test-the-container-health--prediction)
   - [Step 6: Inspect Inside the Container (Security Verification)](#step-6-inspect-inside-the-container-security-verification)
   - [Step 7: Simulate Production Resource Limits (CPU & RAM)](#step-7-simulate-production-resource-limits-cpu--ram)
   - [Step 8: Stop and Clean Up](#step-8-stop-and-clean-up)
6. [MLOps Interview Questions & Key Takeaways](#6-mlops-interview-questions--key-takeaways)

---

## 1. Docker 101: Fundamentals for Beginners

### What is Docker?
**Docker** is a platform that packages an application and all its required files, libraries, dependencies, and runtime settings into an **isolated, standardized unit** called a **container**.

### The "It Works on My Machine" Problem in ML
In machine learning, code that works perfectly on your laptop will almost certainly break when deployed to a server or Kubernetes cluster:

```text
Student's Laptop (Windows/Mac):     Production Server (Linux Kubernetes):
• Python 3.10.12                   • Python 3.11 (Breaks syntax & dependencies!)
• Scikit-learn 1.3.0               • Scikit-learn 1.4.0 (Joblib deserialization crashes!)
• C++ Build Tools installed        • Minimal Linux (Missing C/C++ BLAS libraries!)
• Windows paths (C:\model.joblib)  • Linux paths (/app/model.joblib)
────────────────────────────────    ──────────────────────────────────────────────────
      Result: IT WORKS!                 Result: CRASH AT 3:00 AM IN PRODUCTION! 💥
```

**The Solution:** Docker freezes **everything** inside an immutable box:
1. The exact operating system environment (Debian Linux).
2. The exact Python version (Python 3.10).
3. The exact library versions (`scikit-learn==1.3.0`, `fastapi`, `numpy`).
4. The trained ML model artifact (`model.joblib`).
5. The serving web application code (`app.py`).

Once packaged, the container runs identically on your laptop, an AWS EC2 instance, or a Google Cloud Kubernetes cluster.

---

### The 3 Core Primitives: Dockerfile, Image & Container
Think of baking a cake:

| Primitive | Analogy | Description |
| :--- | :--- | :--- |
| **Dockerfile** | **The Recipe** | A plain text file containing sequential instructions on how to set up the OS, install Python packages, and copy code. |
| **Docker Image** | **The Frozen Cake** | The compiled, read-only snapshot built from the Dockerfile. It contains all code, libraries, and files frozen in time. |
| **Docker Container**| **Eating the Cake** | A live, running process created from an image. You can start, stop, pause, and run multiple containers from a single image. |

---

### Docker Containers vs Virtual Machines

```mermaid
graph TD
    subgraph VM["Heavyweight: Virtual Machine (GBs)"]
        App1["ML Model / App"]
        Deps1["Libraries & Binaries"]
        GuestOS["Full Guest OS (Ubuntu/Debian)"]
        Hypervisor["Hypervisor (Type 1 / 2)"]
        HostHW1["Host Hardware & Kernel"]
    end

    subgraph DockerCont["Lightweight: Docker Container (MBs)"]
        App2["ML Model / App"]
        Deps2["Libraries & Binaries"]
        DockerEngine["Docker Engine (Shared Linux Kernel)"]
        HostHW2["Host Hardware & Kernel"]
    end
```

- **Virtual Machines (VMs)**: Each VM boots a complete, separate operating system (including its own kernel, device drivers, and gigabytes of disk space). They take minutes to boot.
- **Docker Containers**: Containers share the **host's Linux kernel**. They only contain the user-space libraries and application code. They start in **milliseconds** and consume tiny amounts of memory.

---

### Why Docker Desktop is Needed on Windows & Mac
Linux containers require a **Linux Kernel** to run.
- Windows and macOS do **not** run a Linux kernel natively.
- **Docker Desktop** runs a lightweight Linux subsystem in the background (**WSL 2 on Windows**) so that your laptop can execute Linux containers natively.
- The `docker` command in your terminal is just a client CLI that talks to the background Docker Engine daemon.

---

## 2. Critical Container Networking & Execution Rules

### The `0.0.0.0` vs `127.0.0.1` Rule
When running a web server like FastAPI/Uvicorn:
- `127.0.0.1` (localhost) means **"listen only to requests originating from inside this exact container"**. If Uvicorn listens on `127.0.0.1`, requests from your laptop's browser cannot reach it!
- `0.0.0.0` means **"listen on all network interfaces"**. This allows Docker to forward traffic from your host computer into the container.
> ⚠️ **Rule**: Always configure servers inside Docker to bind to `--host 0.0.0.0`.

---

### Port Mapping Explained (`-p 8000:8000`)
Containers are isolated network sandboxes. To access your FastAPI server from your browser, you must punch a hole through the container wall:

```text
Your Laptop (Host Machine)                 Docker Container Sandbox
[ Browser: http://localhost:8000 ]  ──────► [ Container Port 8000 (FastAPI) ]
                                      ▲
                             -p HOST:CONTAINER
```
- The first number is the **Host Port** (on your laptop).
- The second number is the **Container Port** (inside the container).
- `-p 8000:8000` maps your laptop's port 8000 to the container's port 8000.

---

### Foreground vs Detached Mode (`-d`)
- `docker run -p 8000:8000 ml-app`: Runs in **foreground mode**. Terminal is locked with container output. Closing the terminal kills the container.
- `docker run -d -p 8000:8000 --name ml-api ml-app`: Runs in **detached mode (`-d`)**. The container runs in the background, freeing your terminal immediately.
- Use `docker logs -f ml-api` to view output streams in real-time.

---

## 3. The 3-Level Dockerfile Build-Up in this Lab

To build deep engineering intuition, this lab provides 3 progressive Dockerfiles:

```mermaid
graph LR
    L1["Level 1: Minimal Dockerfile<br/>(Dockerfile.minimal)<br/>• 5 Core Directives<br/>• Single Stage"] 
    --> L2["Level 2: The Bloated Reality<br/>(Dockerfile.naive)<br/>• gcc, build-essential trapped<br/>• Dev tools included<br/>• Size: ~1.2 GB"]
    --> L3["Level 3: Production Multi-Stage<br/>(Dockerfile.multistage / Dockerfile)<br/>• Builder & Runtime Stages<br/>• Dependency Pruning<br/>• Non-Root Security<br/>• Size: ~310 MB (70%+ Less!)"]
```

---

### Level 1: The Minimal Dockerfile (`Dockerfile.minimal`)
[Dockerfile.minimal](./Dockerfile.minimal) teaches the **5 essential directives** every engineer must know:

```dockerfile
# 1. FROM: Base OS and Python runtime
FROM python:3.10-slim

# 2. WORKDIR: Default folder inside the container
WORKDIR /app

# 3. COPY & RUN: Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. COPY: Copy application code and model weights
COPY . .

# 5. EXPOSE & CMD: Define listening port and startup command
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

### Level 2: The Bloated Reality in ML (`Dockerfile.naive`)
In production teams, [Dockerfile.naive](./Dockerfile.naive) illustrates the common mistakes that result in massive images (**~1.2 GB – 1.4 GB**):
1. **Trapped Compilers**: Installs `build-essential`, `gcc`, `g++`, and `python3-dev` to compile C/C++ packages (NumPy, Cython). These remain permanently inside the final image.
2. **Unpruned Dependencies**: Uses [`requirements-bloated.txt`](./requirements-bloated.txt), pulling in `jupyterlab`, `matplotlib`, `seaborn`, `pytest`, and `black`.
3. **Uncleared Caches**: Does not use `--no-cache-dir`, leaving hundreds of megabytes of wheel archives in `/root/.cache/pip` and apt package lists in `/var/lib/apt/lists/`.
4. **Security Risk**: Runs as the `root` user.

---

### Level 3: Production Multi-Stage Optimized (`Dockerfile.multistage` / `Dockerfile`)
[Dockerfile.multistage](./Dockerfile.multistage) (and [Dockerfile](./Dockerfile)) solves all the above problems using a **2-stage multi-stage pipeline**:

```dockerfile
# =============================================================================
# STAGE 1: Builder (Heavy build-time dependencies & wheel compilation)
# =============================================================================
FROM python:3.10-slim AS builder

WORKDIR /build

# 1. Install compiler tools required to build native C extensions
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential gcc && rm -rf /var/lib/apt/lists/*

# 2. Create an isolated virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# 3. Install pruned dependencies into /opt/venv without pip cache
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# =============================================================================
# STAGE 2: Runtime (Minimal, secure production image - 70%+ smaller)
# =============================================================================
FROM python:3.10-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# 1. Install curl for healthcheck & purge apt lists immediately
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl && rm -rf /var/lib/apt/lists/*

# 2. Copy ONLY the clean virtual environment from the builder stage
COPY --from=builder /opt/venv /opt/venv

# 3. Non-root user for security (Principle of Least Privilege)
RUN useradd --create-home --uid 1000 --shell /bin/bash appuser

# 4. Copy application files with unprivileged ownership
COPY --chown=appuser:appuser app.py train_model.py ./

USER appuser

# 5. Native Docker healthcheck probe
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## 4. The 3 Advanced MLOps Optimization Concepts

### Concept 1: Multi-Stage Docker Builds
- Stage 1 is labeled `AS builder`. It has full access to `gcc`, `make`, and header files.
- Stage 2 is labeled `AS runtime`. It starts completely fresh from `python:3.10-slim`.
- The directive:
  ```dockerfile
  COPY --from=builder /opt/venv /opt/venv
  ```
  transfers the ready-to-run Python packages, while **leaving all compilers, temp files, and build tools behind in the discarded builder stage**.

### Concept 2: Dependency Pruning
- **Separate Serving from Training**: In development, you need Jupyter, Matplotlib, and Pytest. For inference, you only need Scikit-learn, FastAPI, and Uvicorn.
- **`--no-cache-dir`**: Prevents pip from caching `.whl` files on disk.
- **`PYTHONDONTWRITEBYTECODE=1`**: Prevents Python from writing `.pyc` files during container startup.
- **`rm -rf /var/lib/apt/lists/*`**: Deletes temporary package indexes created by `apt-get update`.

### Concept 3: Layer Caching & Volatility Ordering
Docker executes instructions in ordered, read-only cached layers. If a layer changes, **that layer and every layer below it are invalidated and re-executed**.

We order directives by **volatility** (least frequently changing ➔ most frequently changing):
1. **Base Image** (`FROM python:3.10-slim`): Changes once a year (Cached ✅).
2. **System packages** (`apt-get install curl`): Rarely changes (Cached ✅).
3. **Dependencies** (`COPY requirements.txt` + `RUN pip install`): Changes when libraries update (Cached ✅).
4. **Application Code** (`COPY app.py .`): Changes multiple times a day (Only this step rebuilds in <1s!).

---

## 5. Step-by-Step Hands-on Guide

### Prerequisite: Verify Docker Engine is Running
Open PowerShell or your terminal and confirm Docker Desktop is active:
```powershell
docker version
```
*(Ensure both `Client` and `Server` return without errors).*

---

### Step 1: Build the Bloated Baseline Image
Navigate to the lab folder and build the naive single-stage image:
```powershell
cd "d:\Reading_Resources\AI Engineering\Superiors\IT_Infra\hands_on\02-containerization-docker"

docker build -f Dockerfile.naive -t ml-app:naive .
```
*(Notice how it installs `build-essential`, `jupyterlab`, `matplotlib`, and retains all download caches).*

---

### Step 2: Build the Multi-Stage Optimized Image
Build the multi-stage optimized image:
```powershell
docker build -f Dockerfile.multistage -t ml-app:multistage .
```
*(Notice Docker executes Stage 1 [builder] and then starts fresh in Stage 2 [runtime], copying only `/opt/venv`).*

---

### Step 3: Run the 70%+ Footprint Reduction Verification
Execute the automated comparison script:
```powershell
python verify_reduction.py
```

#### Expected Terminal Report:
```text
======================================================================
 🐳 DOCKER ML ENVIRONMENT FOOTPRINT REDUCTION REPORT
======================================================================

🔍 Inspecting Docker images...

📦 Baseline Naive Image    (ml-app:naive        ):  1248.5 MB
🚀 Multi-Stage Optimized  (ml-app:multistage   ):   312.4 MB
----------------------------------------------------------------------
💾 Storage Saved                              :   936.1 MB
📉 Total Footprint Reduction                   :     74.98 %
----------------------------------------------------------------------
✅ SUCCESS: Footprint reduction exceeds the 70.0% target threshold! 🎉
======================================================================
```

---

### Step 4: Launch the Production Container
Start the optimized container in detached mode:
```powershell
docker run -d -p 8000:8000 --name ml-api ml-app:multistage
```

Check that the container is healthy:
```powershell
docker ps
```

---

### Step 5: Test the Container (Health & Prediction)

#### Automated Test Suite:
Run the end-to-end integration test:
```powershell
python test_container.py
```

#### Manual Testing (PowerShell):
> 💡 **Note for Windows PowerShell Users**: In PowerShell, `curl` is an alias for `Invoke-WebRequest`. Use `Invoke-RestMethod` to send clean JSON without parameter errors:

```powershell
# 1. Healthcheck probe
Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get

# 2. Prediction request
Invoke-RestMethod -Uri "http://localhost:8000/predict" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"features": [1.2, -0.5, 3.1, 0.0, 2.7]}'
```

Or using `curl.exe` with stop-parsing:
```powershell
curl.exe --% -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{\"features\": [1.2, -0.5, 3.1, 0.0, 2.7]}"
```

#### Interactive Swagger Documentation:
Open in your browser:
👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

---

### Step 6: Inspect Inside the Container (Security Verification)
Access the live container shell:
```powershell
docker exec -it ml-api bash
```

Inside the container terminal, run:
```bash
whoami         # Output: appuser (Verified: running as unprivileged user!)
pwd            # Output: /app
which gcc      # Output: empty (Verified: build compilers completely eliminated!)
exit
```

---

### Step 7: Simulate Production Resource Limits (CPU & RAM)
In Kubernetes or cloud environments, unconstrained containers can consume all node memory. Test hard resource limits locally:

```powershell
# Stop current container
docker stop ml-api
docker rm ml-api

# Run with 1 CPU core and 512MB RAM cap
docker run -d -p 8000:8000 \
    --name ml-api-constrained \
    --cpus="1.0" \
    --memory="512m" \
    ml-app:multistage
```

Monitor live CPU/RAM usage in real time:
```powershell
docker stats ml-api-constrained
```
*(Press `Ctrl + C` to exit stats).*

---

### Step 8: Stop and Clean Up
When finished with the lab:
```powershell
docker stop ml-api-constrained
docker rm ml-api-constrained
```

---

## 6. MLOps Interview Questions & Key Takeaways

| Interview Question | Production Answer |
| :--- | :--- |
| **Why should you avoid `python:latest` or `ubuntu:latest`?** | `:latest` tags are mutable. When upstream maintainers push new versions, your builds can break unexpectedly. Always pin explicit tags like `python:3.10-slim`. |
| **How does a multi-stage build improve security?** | By discarding compilers (`gcc`, `make`) and development packages in Stage 1, attackers cannot compile reverse shells or malicious binaries inside the production container. |
| **Why copy an isolated virtual environment (`/opt/venv`) instead of installing packages into system Python?** | It creates a clean, self-contained directory that can be transferred across build stages in a single `COPY --from=builder /opt/venv /opt/venv` instruction without dragging in OS-level files. |
| **What happens if Uvicorn listens on `127.0.0.1` inside Docker?** | The container becomes unreachable from the outside. Containers must bind to `0.0.0.0` to receive forwarded traffic from the host machine. |
| **How does layer caching save CI/CD time?** | Copying `requirements.txt` and installing packages *before* copying application code ensures that everyday code edits only rebuild the final `COPY` layer in under a second, rather than reinstalling packages every time. |
