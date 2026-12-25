FROM python:3.12-slim

LABEL maintainer="Priyanshu Soni"
LABEL description="CloudMart E-commerce Application"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=8000 \
    DB_PATH=/data/orders.db

WORKDIR /app

RUN groupadd --gid 10001 cloudmart \
    && useradd --uid 10001 --gid cloudmart --no-create-home cloudmart \
    && mkdir -p /data \
    && chown cloudmart:cloudmart /data

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY --chmod=644 app.py index.html ./

USER cloudmart

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:' + os.environ['PORT'] + '/health', timeout=3)" || exit 1

CMD ["python", "app.py"]
