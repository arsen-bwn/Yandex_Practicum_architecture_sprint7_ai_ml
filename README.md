# Документация по проекту

Полное описание проекта, заданий и решений: **[тут Project_template.md](Project_template.md)**.

# RAG-бот для QuantumForge Software

Бот отвечает на вопросы по корпоративной базе знаний. Используются только локальные модели (без API-ключей).

## Быстрый старт

```bash
pip install -r requirements.txt
python3 src/api.py
```

Или через Docker:

```bash
docker compose up
```

API: http://localhost:8000. При первом запуске без индекса бот сам создаст его из `knowledge_base/` (займёт несколько минут).

## Что внутри

- **Эмбеддинги:** sentence-transformers/all-MiniLM-L6-v2 (локально)
- **Поиск:** FAISS
- **Ответ:** извлечение релевантного фрагмента из найденных документов (без облачной LLM)
- **API:** FastAPI, эндпоинт `POST /ask`

## Требования

- Python 3.11+
- 4 GB RAM, ~1–2 GB на диске для моделей
- Docker — по желанию

## Примеры

Проверка: `curl http://localhost:8000/health`

Вопрос:
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Где находится штаб-квартира QuantumForge Software?"}'
```

Бот отвечает по базе знаний; на вопросы вне базы говорит «В базе знаний нет информации».

## Структура

- `src/bot.py` — логика бота
- `src/api.py` — REST API
- `src/build_index.py` — пересборка индекса
- `knowledge_base/` — документы (Markdown)
- `faiss_index/` — векторный индекс (создаётся при первом запуске)

Пересборка индекса: удалить `faiss_index/` и перезапустить бота или выполнить `python3 src/build_index.py`. В Docker: `FORCE_REBUILD_INDEX=true` в `docker-compose.yml`, затем `docker compose up`.


