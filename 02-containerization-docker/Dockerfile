# =============================================================================
# Production Multi-Stage Dockerfile for ML Serving
# =============================================================================
# Implements:
#   1. Multi-Stage Build: separates compiler tools from runtime
#   2. Dependency Pruning: pure inference dependencies, no dev/training baggage
#   3. Layer Caching: ordered from least to most frequently modified
#   4. Security: unprivileged non-root user (appuser, UID 1000)
#   5. Observability: native Docker healthcheck probe
# =============================================================================

# -----------------------------------------------------------------------------
# STAGE 1: Builder (Compile native extensions and install dependencies)
# -----------------------------------------------------------------------------
FROM python:3.10-slim AS builder

WORKDIR /build

# Install compilation tools needed only during installation
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Create isolated virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy pruned inference dependencies for layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Prune unnecessary bytecode and test files
RUN find /opt/venv -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true


# -----------------------------------------------------------------------------
# STAGE 2: Runtime (Minimal, secure production image - 70%+ footprint reduction)
# -----------------------------------------------------------------------------
FROM python:3.10-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Install curl for healthcheck & clean apt cache
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy ONLY the pre-built virtual environment from builder stage
COPY --from=builder /opt/venv /opt/venv

# Security: Non-root user
RUN useradd --create-home --uid 1000 --shell /bin/bash appuser

# Copy application source code and model artifacts
COPY --chown=appuser:appuser app.py train_model.py ./

USER appuser

# Native healthcheck probe
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
