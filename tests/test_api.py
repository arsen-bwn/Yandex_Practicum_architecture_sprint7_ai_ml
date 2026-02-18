"""
Тестовый скрипт для проверки работы API
Отправляет HTTP запросы к API боту
"""

import sys
from pathlib import Path
import requests
import json
import time

# Добавить корень проекта в sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


API_URL = "http://localhost:8000"


def wait_for_api():
    """Ожидание готовности API"""
    print("Ожидание запуска API...")
    max_attempts = 30
    
    for i in range(max_attempts):
        try:
            response = requests.get(f"{API_URL}/health", timeout=2)
            if response.status_code == 200:
                print("API готов к работе!")
                return True
        except requests.exceptions.RequestException:
            pass
        
        time.sleep(1)
        if (i + 1) % 5 == 0:
            print(f"Ожидание... ({i + 1}/{max_attempts})")
    
    print("API не отвечает")
    return False


def test_health():
    """Тест health check эндпоинта"""
    print("\n" + "=" * 80)
    print("ТЕСТ: Health Check")
    print("=" * 80)
    
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Статус: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Ошибка: {e}")
        return False


def test_root():
    """Тест корневого эндпоинта"""
    print("\n" + "=" * 80)
    print("ТЕСТ: Root Endpoint")
    print("=" * 80)
    
    try:
        response = requests.get(f"{API_URL}/")
        print(f"Статус: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Ошибка: {e}")
        return False


def test_question(question: str, should_know: bool = True):
    """
    Тест вопроса к боту
    
    Args:
        question: Вопрос для бота
        should_know: Должен ли бот знать ответ
    """
    print("\n" + "=" * 80)
    print(f"ВОПРОС: {question}")
    print("=" * 80)
    
    try:
        response = requests.post(
            f"{API_URL}/ask",
            json={"question": question},
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Статус: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nОТВЕТ:\n{data['answer']}")
            print(f"\nИСТОЧНИКИ:")
            for source in data['sources']:
                print(f"  - {source}")
            
            # Проверка корректности
            if not should_know:
                answer_lower = data['answer'].lower()
                admits_unknown = any(phrase in answer_lower for phrase in [
                    "нет информации",
                    "не знаю",
                    "не могу найти",
                    "не могу ответить",
                    "не содержится",
                    "отсутствует",
                    "извините"
                ])
                
                if admits_unknown:
                    print("\n[OK] Бот корректно признал незнание")
                else:
                    print("\n[WARNING] Бот возможно придумал ответ!")
        else:
            print(f"Ошибка: {response.text}")
        
        return response.status_code == 200
    except Exception as e:
        print(f"Ошибка: {e}")
        return False


def main():
    """Основная функция тестирования"""
    print("=" * 80)
    print("ТЕСТИРОВАНИЕ API RAG-БОТА")
    print("=" * 80)
    
    # Ожидание запуска API
    if not wait_for_api():
        print("\nAPI не запущен. Запустите сервер командой:")
        print("  python api.py")
        print("или через Docker:")
        print("  docker-compose up")
        return
    
    # Базовые тесты
    test_root()
    test_health()
    
    # Вопросы с ответами
    print("\n" + "=" * 80)
    print("ТЕСТЫ: Вопросы с информацией в базе знаний")
    print("=" * 80)
    
    questions_with_answers = [
        "Где находится штаб-квартира компании?",
        "Какие технологии используются для CI/CD?",
        "Как сбросить пароль?",
        "Что делать в первый день работы?",
        "Какой базовый URL для API?"
    ]
    
    for question in questions_with_answers:
        test_question(question, should_know=True)
        time.sleep(1)
    
    # Вопросы без ответов
    print("\n" + "=" * 80)
    print("ТЕСТЫ: Вопросы БЕЗ информации в базе знаний")
    print("=" * 80)
    
    questions_without_answers = [
        "Какая погода в Хельсинки?",
        "Сколько стоит биткоин?",
        "Когда следующая зарплата?",
        "Какой рецепт борща?",
        "Кто президент Финляндии?"
    ]
    
    for question in questions_without_answers:
        test_question(question, should_know=False)
        time.sleep(1)
    
    print("\n" + "=" * 80)
    print("ТЕСТИРОВАНИЕ API ЗАВЕРШЕНО")
    print("=" * 80)


if __name__ == "__main__":
    main()
