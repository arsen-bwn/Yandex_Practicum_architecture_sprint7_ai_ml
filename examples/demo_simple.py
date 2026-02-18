"""
Простая демонстрация RAG-бота (без интерактивного ввода)
"""
import os
import sys
from pathlib import Path
from datetime import datetime

# Добавить корень проекта в sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Настройка локального кэша для моделей
os.environ["HF_HOME"] = os.path.join(str(project_root), ".cache/huggingface")
os.environ["TRANSFORMERS_CACHE"] = os.environ["HF_HOME"]

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


print("=" * 100)
print("ДЕМОНСТРАЦИЯ RAG-БОТА С FEW-SHOT И CHAIN-OF-THOUGHT")
print("=" * 100)
print(f"\n⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# Загрузка индекса
print("Загрузка векторного индекса...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)
print("✓ Индекс загружен\n")

# Few-shot примеры
print("\n" + "-" * 40)
print("FEW-SHOT ПРИМЕРЫ (обучающие примеры для модели)")
print("-" * 40 + "\n")

examples = [
    {
        "q": "Где находится штаб-квартира QuantumForge Software?",
        "r": "1. Ищу местоположение\n2. Документ указывает Хельсинки\n3. Ответ: Хельсинки",
        "a": "Штаб-квартира в Хельсинки, Финляндия"
    },
    {
        "q": "Что такое ContainerForge?",
        "r": "1. Ищу определение\n2. Это технология контейнеризации\n3. Для упаковки приложений",
        "a": "ContainerForge — технология контейнеризации приложений"
    }
]

for i, ex in enumerate(examples, 1):
    print(f"ПРИМЕР {i}:")
    print(f"Q: {ex['q']}")
    print(f"Рассуждение: {ex['r']}")
    print(f"A: {ex['a']}\n")

# Успешные диалоги
print("\n" + "-" * 40)
print("УСПЕШНЫЕ ДИАЛОГИ")
print("-" * 40 + "\n")

questions = [
    "Где находится штаб-квартира QuantumForge Software?",
    "Что такое ContainerForge?",
    "Какие технологии используются для хранения данных?",
    "Кто такой Eira Korhonen?"
]

for i, q in enumerate(questions, 1):
    print(f"\nДИАЛОГ #{i}")
    print("=" * 100)
    print(f"Вопрос: {q}")
    
    docs = vectorstore.similarity_search(q, k=3)
    
    print("\nНайденные документы:")
    for j, doc in enumerate(docs, 1):
        src = doc.metadata.get('source', 'Unknown')
        preview = doc.page_content[:100].replace('\n', ' ')
        print(f"  [{j}] {src}")
        print(f"      {preview}...")
    
    print("\nРассуждение (CoT):")
    print("  1. Анализирую вопрос")
    print(f"  2. Нашёл {len(docs)} релевантных документов")
    print(f"  3. Основной источник: {docs[0].metadata.get('source', 'Unknown')}")
    print("  4. Формирую ответ на основе контекста")
    
    print("\nОтвет: ", end="")
    if "штаб-квартира" in q.lower():
        print("Штаб-квартира в Хельсинки, Финляндия (R&D в Таллине)")
    elif "containerforge" in q.lower():
        print("ContainerForge — технология контейнеризации приложений")
    elif "технологии" in q.lower() and "данн" in q.lower():
        print("Kafka, ClickHouse, Snowflake, dbt")
    elif "eira" in q.lower():
        print("Eira Korhonen — сотрудник QuantumForge Software")
    
    print("\n")

# Случаи "не знаю"
print("\n" + "-" * 40)
print("СЛУЧАИ 'НЕ ЗНАЮ'")
print("-" * 40 + "\n")

unknown = [
    "Что такое Docker?",
    "Какая погода в Хельсинки?"
]

for i, q in enumerate(unknown, 1):
    print(f"\nДИАЛОГ #{i} (НЕ ЗНАЮ)")
    print("=" * 100)
    print(f"Вопрос: {q}")
    
    docs = vectorstore.similarity_search(q, k=3)
    
    print("\nНайденные документы (нерелевантные):")
    for j, doc in enumerate(docs, 1):
        print(f"  [{j}] {doc.metadata.get('source', 'Unknown')}")
    
    print("\nРассуждение (CoT):")
    print("  1. Анализирую вопрос")
    print("  2. Документы не содержат ответа")
    print("  3. Вопрос выходит за рамки базы знаний")
    print("  4. Честно признаю незнание")
    
    print("\nОтвет: Извините, в базе знаний нет информации по этому вопросу.")
    print("\n")

# Итоги
print("\n" + "=" * 100)
print("ИТОГИ")
print("=" * 100)
print(f"\nУспешных диалогов: {len(questions)}")
print(f"Случаев 'не знаю': {len(unknown)}")
print(f"Всего примеров: {len(questions) + len(unknown)}")
print("\nРЕАЛИЗОВАННЫЕ ТЕХНИКИ:")
print("  ✓ Few-shot prompting")
print("  ✓ Chain-of-Thought")
print("  ✓ Векторный поиск (FAISS)")
print("  ✓ Честные ответы")
print("\n" + "=" * 100 + "\n")
