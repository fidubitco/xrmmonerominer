FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir \
    requests \
    prometheus-client

# Copy optimizer scripts
COPY autonomous_optimizer.py /app/
COPY bruteforce_optimizer.py /app/
COPY live_optimizer.py /app/
COPY run_optimizer.py /app/

# Make scripts executable
RUN chmod +x /app/*.py

# Default to live optimizer
CMD ["python", "-u", "/app/live_optimizer.py"]
