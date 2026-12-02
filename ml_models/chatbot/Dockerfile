# syntax=docker/dockerfile:1
# Worker del chatbot de Telegram (long polling, sin puerto HTTP).
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY bot.py ./bot.py

CMD ["python", "bot.py"]
