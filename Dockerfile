FROM python:3.11-slim

# Prevent Python from writing .pyc files and force unbuffered output for STDIO
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code, SQLite database, and Markdown documentation
COPY src/ /app/src/
COPY data/ /app/data/
COPY docs/ /app/docs/

# MCP protocol requires clean STDIO communication
ENTRYPOINT ["python3", "-m", "src.server"]
