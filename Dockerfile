FROM python:3.11-slim

WORKDIR /app

# Build deps for pypdf / lxml (avoid bloat, keep it minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install runtime deps first (better layer caching)
COPY pyproject.toml README.md ./
RUN pip install --no-cache-dir .

# Copy source
COPY src ./src

# Mount point for user documents
RUN mkdir -p /documents

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/src

ENTRYPOINT ["python", "-m", "mcp_docs.server"]
