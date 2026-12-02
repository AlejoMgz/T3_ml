# syntax=docker/dockerfile:1
# Servicio único: FastAPI (API) + frontend estático servido por la misma app.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./
COPY frontend/index.html ./static/index.html
COPY frontend/config.js ./static/config.js

EXPOSE 8080

CMD ["sh", "-c", "gunicorn main:app -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:${PORT:-8080}"]
