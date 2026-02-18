.PHONY: help install run test test-api docker-build docker-up docker-down clean

help:
	@echo "Доступные команды:"
	@echo "  make install       - Установка зависимостей"
	@echo "  make build-index   - Создание векторного индекса"
	@echo "  make run           - Запуск бота в интерактивном режиме"
	@echo "  make api           - Запуск API сервера"
	@echo "  make test          - Запуск тестов бота"
	@echo "  make test-api      - Запуск тестов API"
	@echo "  make test-security - Запуск тестов безопасности"
	@echo "  make demo          - Демонстрация RAG с Few-shot + CoT"
	@echo "  make demo-security - Демонстрация защиты от инъекций"
	@echo "  make docker-build  - Сборка Docker образа"
	@echo "  make docker-up     - Запуск через Docker Compose"
	@echo "  make docker-down   - Остановка Docker контейнеров"
	@echo "  make clean         - Очистка временных файлов"

install:
	python -m venv .venv
	.venv/bin/pip install -r requirements.txt
	@echo "Зависимости установлены. Используются локальные модели HuggingFace."

run:
	python src/bot.py

api:
	python src/api.py

build-index:
	python src/build_index.py

test:
	python tests/test_bot.py

test-api:
	python tests/test_api.py

test-security:
	python tests/test_security.py

demo:
	python examples/demo_simple.py

demo-security:
	python examples/demo_security_simple.py

docker-build:
	docker compose build

docker-up:
	docker compose up -d
	@echo "API доступен по адресу: http://localhost:8000"

docker-down:
	docker compose down

clean:
	rm -rf __pycache__
	rm -rf .venv
	rm -rf faiss_index
	rm -rf results
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
