FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir \
    "python-telegram-bot[job-queue]==20.7" \
    requests

# Copy bot script
COPY bot.py /app/bot.py

RUN chmod +x /app/bot.py

# Health check
HEALTHCHECK --interval=60s --timeout=10s --start-period=10s --retries=3 \
    CMD pgrep -f bot.py || exit 1

CMD ["python", "-u", "/app/bot.py"]
