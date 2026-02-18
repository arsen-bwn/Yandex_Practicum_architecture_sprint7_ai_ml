"""
API сервер для RAG-бота
Предоставляет REST API для взаимодействия с ботом
"""

import sys
from pathlib import Path
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

# Добавить корень проекта в sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.bot import QuantumForgeRAGBot

# Глобальная переменная для бота
_bot_instance = None


def get_bot() -> QuantumForgeRAGBot:
    """Получить экземпляр бота"""
    if _bot_instance is None:
        raise HTTPException(status_code=503, detail="Бот не инициализирован")
    return _bot_instance


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Управление жизненным циклом приложения"""
    global _bot_instance
    # Startup
    print("Инициализация бота...")
    _bot_instance = QuantumForgeRAGBot()
    # Проверяем переменную окружения для принудительной пересборки индекса
    import os
    force_rebuild = os.getenv("FORCE_REBUILD_INDEX", "false").lower() in ("true", "1", "yes")
    if force_rebuild:
        print("FORCE_REBUILD_INDEX=true: Принудительная пересборка индекса")
    _bot_instance.initialize(force_rebuild=force_rebuild)
    print(f"[DEBUG] Bot instance after init: {_bot_instance is not None}")
    print("Бот готов к работе!")
    yield
    # Shutdown
    print("Остановка бота...")


app = FastAPI(
    title="QuantumForge RAG Bot API",
    description="API для интеллектуального бота на основе RAG",
    version="1.0.0",
    lifespan=lifespan
)


class QuestionRequest(BaseModel):
    """Модель запроса с вопросом"""
    question: str


class AnswerResponse(BaseModel):
    """Модель ответа бота"""
    answer: str
    sources: list[str]


@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {
        "message": "QuantumForge RAG Bot API",
        "version": "1.0.0",
        "status": "active"
    }


@app.get("/health")
async def health():
    """Проверка здоровья сервиса"""
    return {
        "status": "healthy",
        "bot_initialized": _bot_instance is not None
    }


@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """
    Задать вопрос боту
    
    Args:
        request: Запрос с вопросом
        
    Returns:
        Ответ бота с источниками
    """
    current_bot = get_bot()
    
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Вопрос не может быть пустым")
    
    try:
        result = current_bot.ask(request.question)
        return AnswerResponse(
            answer=result["answer"],
            sources=list(set(result["sources"]))
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при обработке вопроса: {str(e)}")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
