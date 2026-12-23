FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY backend/ .
COPY data/ingredients.json /data/ingredients.json

RUN mkdir -p /app/collected_static /app/media

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "foodgram.wsgi:application"]