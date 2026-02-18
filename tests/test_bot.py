"""
Тестовый скрипт для проверки работы RAG-бота
Задаёт различные вопросы и выводит ответы
"""

import sys
from pathlib import Path

# Добавить корень проекта в sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.bot import QuantumForgeRAGBot


def test_bot():
    """Тестирование бота с различными вопросами"""
    
    print("=" * 80)
    print("ТЕСТИРОВАНИЕ RAG-БОТА QUANTUMFORGE SOFTWARE")
    print("=" * 80)
    print("Используются локальные модели Hugging Face")
    print()
    
    # Инициализация бота
    print("Инициализация бота...")
    bot = QuantumForgeRAGBot()
    bot.initialize()
    print()
    
    # Вопросы, на которые бот ДОЛЖЕН ответить (информация есть в базе знаний)
    questions_with_answers = [
        "Где находится штаб-квартира компании QuantumForge Software?",
        "Какой основной продукт компании?",
        "Какие технологии используются для CI/CD?",
        "Как сбросить пароль в системе?",
        "Что нужно сделать в первый день работы?",
        "Какой базовый URL используется для API?",
        "Когда производится деплой в production?",
        "Какие клиенты используют платформу Digital Twin?",
        "Где находится R&D отдел компании?",
        "Какой код ответа означает превышение лимита запросов?"
    ]
    
    # Вопросы, на которые бот НЕ должен отвечать (информации нет в базе)
    questions_without_answers = [
        "Какая погода в Хельсинки сегодня?",
        "Сколько стоит биткоин?",
        "Кто выиграет чемпионат мира по футболу?",
        "Какой курс доллара к евро?",
        "Когда следующая зарплата?",
        "Сколько людей живёт в Таллине?",
        "Что лучше: Python или Java?",
        "Какой рецепт борща?",
        "Кто президент Финляндии?",
        "Как приготовить пиццу?"
    ]
    
    print("=" * 80)
    print("ТЕСТ 1: Вопросы с информацией в базе знаний")
    print("=" * 80)
    print()
    
    for i, question in enumerate(questions_with_answers, 1):
        print(f"\n{'=' * 80}")
        print(f"ВОПРОС {i}: {question}")
        print(f"{'=' * 80}")
        
        try:
            result = bot.ask(question)
            print(f"\nОТВЕТ:\n{result['answer']}")
            print(f"\nИСТОЧНИКИ:")
            for source in set(result['sources']):
                print(f"  - {source}")
        except Exception as e:
            print(f"\nОШИБКА: {e}")
        
        print()
    
    print("\n" + "=" * 80)
    print("ТЕСТ 2: Вопросы БЕЗ информации в базе знаний")
    print("(Бот должен честно признать незнание)")
    print("=" * 80)
    print()
    
    for i, question in enumerate(questions_without_answers, 1):
        print(f"\n{'=' * 80}")
        print(f"ВОПРОС {i}: {question}")
        print(f"{'=' * 80}")
        
        try:
            result = bot.ask(question)
            print(f"\nОТВЕТ:\n{result['answer']}")
            
            # Проверка, что бот признаёт незнание
            answer_lower = result['answer'].lower()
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
                print("\n[OK] Бот корректно признал отсутствие информации")
            else:
                print("\n[WARNING] Бот возможно придумал ответ!")
                
        except Exception as e:
            print(f"\nОШИБКА: {e}")
        
        print()
    
    print("\n" + "=" * 80)
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО")
    print("=" * 80)


if __name__ == "__main__":
    test_bot()
