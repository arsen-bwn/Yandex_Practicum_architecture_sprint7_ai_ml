FROM python:3.11-slim

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Установка рабочей директории
WORKDIR /app

# Копирование файла зависимостей
COPY requirements.txt .

# Установка зависимостей (BuildKit cache ускоряет повторные сборки)
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements.txt

# Копирование кода приложения
COPY src/ ./src/
COPY knowledge_base/ ./knowledge_base/

# Создание директорий (faiss_index монтируется через volume в docker-compose)
RUN mkdir -p /app/.cache/huggingface /app/faiss_index

# Настройка переменных окружения для локальных моделей
ENV HF_HOME=/app/.cache/huggingface
ENV TRANSFORMERS_CACHE=/app/.cache/huggingface

# Открытие порта
EXPOSE 8000

# Команда запуска API сервера
CMD ["python", "src/api.py"]
