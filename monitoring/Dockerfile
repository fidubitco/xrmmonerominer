FROM python:3.11-slim

WORKDIR /app

# Install Prometheus client
RUN pip install --no-cache-dir \
    prometheus-client \
    requests

# Copy exporter script
COPY xmrig-exporter.py /app/exporter.py

RUN chmod +x /app/exporter.py

EXPOSE 9090

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD wget -q --spider http://localhost:9090/metrics || exit 1

CMD ["python", "-u", "/app/exporter.py"]
