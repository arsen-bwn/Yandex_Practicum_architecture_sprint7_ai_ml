"""
Скрипт для создания векторного индекса базы знаний
Использует локальные модели Hugging Face и FAISS для векторного поиска
"""

import os
import time
import json
from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


def build_vector_index(
    knowledge_base_path: str = "knowledge_base",
    index_path: str = "faiss_index",
    chunk_size: int = 1000,
    chunk_overlap: int = 200
):
    """
    Создание векторного индекса базы знаний
    
    Args:
        knowledge_base_path: Путь к директории с документами
        index_path: Путь для сохранения FAISS индекса
        chunk_size: Размер чанка в символах
        chunk_overlap: Перекрытие между чанками
    
    Returns:
        dict: Статистика создания индекса
    """
    
    print("=" * 80)
    print("СОЗДАНИЕ ВЕКТОРНОГО ИНДЕКСА БАЗЫ ЗНАНИЙ")
    print("=" * 80)
    print()
    print("Используются локальные модели Hugging Face (не требуется API ключ)")
    print()
    
    stats = {
        "start_time": time.time(),
        "knowledge_base_path": knowledge_base_path,
        "index_path": index_path,
        "chunk_size": chunk_size,
        "chunk_overlap": chunk_overlap,
    }
    
    # Шаг 1: Загрузка документов
    print("Шаг 1/4: Загрузка документов...")
    print(f"Путь: {knowledge_base_path}")
    
    loader = DirectoryLoader(
        knowledge_base_path,
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True
    )
    
    load_start = time.time()
    documents = loader.load()
    load_time = time.time() - load_start
    
    print(f"Загружено документов: {len(documents)}")
    print(f"Время загрузки: {load_time:.2f} секунд")
    print()
    
    stats["num_documents"] = len(documents)
    stats["load_time"] = load_time
    
    # Шаг 2: Разбиение на чанки
    print("Шаг 2/4: Разбиение документов на чанки...")
    print(f"Размер чанка: {chunk_size} символов")
    print(f"Перекрытие: {chunk_overlap} символов")
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )
    
    split_start = time.time()
    chunks = text_splitter.split_documents(documents)
    split_time = time.time() - split_start
    
    print(f"Создано чанков: {len(chunks)}")
    print(f"Время разбиения: {split_time:.2f} секунд")
    print()
    
    stats["num_chunks"] = len(chunks)
    stats["split_time"] = split_time
    
    # Анализ размеров чанков
    chunk_sizes = [len(chunk.page_content) for chunk in chunks]
    stats["avg_chunk_size"] = sum(chunk_sizes) / len(chunk_sizes)
    stats["min_chunk_size"] = min(chunk_sizes)
    stats["max_chunk_size"] = max(chunk_sizes)
    
    print(f"Средний размер чанка: {stats['avg_chunk_size']:.0f} символов")
    print(f"Минимальный размер: {stats['min_chunk_size']} символов")
    print(f"Максимальный размер: {stats['max_chunk_size']} символов")
    print()
    
    # Шаг 3: Генерация эмбеддингов
    print("Шаг 3/4: Генерация эмбеддингов...")
    print("Модель: all-MiniLM-L6-v2 (Hugging Face)")
    print("Размерность векторов: 384")
    print("Загрузка модели...")
    
    embeddings_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )
    
    embed_start = time.time()
    vectorstore = FAISS.from_documents(chunks, embeddings_model)
    embed_time = time.time() - embed_start
    
    print(f"Время генерации эмбеддингов: {embed_time:.2f} секунд")
    print(f"Скорость: {len(chunks) / embed_time:.2f} чанков/сек")
    print()
    
    stats["embed_time"] = embed_time
    stats["embed_speed"] = len(chunks) / embed_time
    stats["embedding_model"] = "all-MiniLM-L6-v2"
    stats["embedding_dimension"] = 384
    
    # Шаг 4: Сохранение индекса
    print("Шаг 4/4: Сохранение индекса...")
    print(f"Путь: {index_path}")
    
    save_start = time.time()
    vectorstore.save_local(index_path)
    save_time = time.time() - save_start
    
    print(f"Время сохранения: {save_time:.2f} секунд")
    print()
    
    stats["save_time"] = save_time
    
    # Расчёт размера индекса
    index_size = 0
    for file in Path(index_path).glob("*"):
        index_size += file.stat().st_size
    
    stats["index_size_bytes"] = index_size
    stats["index_size_mb"] = index_size / (1024 * 1024)
    
    print(f"Размер индекса на диске: {stats['index_size_mb']:.2f} MB")
    print()
    
    # Общая статистика
    total_time = time.time() - stats["start_time"]
    stats["total_time"] = total_time
    stats["end_time"] = time.time()
    
    print("=" * 80)
    print("ИНДЕКС УСПЕШНО СОЗДАН")
    print("=" * 80)
    print()
    print(f"Общее время: {total_time:.2f} секунд")
    print(f"Документов обработано: {stats['num_documents']}")
    print(f"Чанков создано: {stats['num_chunks']}")
    print(f"Размер индекса: {stats['index_size_mb']:.2f} MB")
    print()
    
    # Сохранение статистики
    stats_file = f"{index_path}/build_stats.json"
    with open(stats_file, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    
    print(f"Статистика сохранена в {stats_file}")
    print()
    
    return stats, vectorstore


def test_index(vectorstore, test_queries=None):
    """
    Тестирование векторного индекса
    
    Args:
        vectorstore: FAISS векторное хранилище
        test_queries: Список тестовых запросов
    """
    
    if test_queries is None:
        test_queries = [
            "Что такое ContainerForge?",
            "Где находится штаб-квартира компании?",
            "Кто такой Eira Korhonen?"
        ]
    
    print("=" * 80)
    print("ТЕСТИРОВАНИЕ ИНДЕКСА")
    print("=" * 80)
    print()
    
    for i, query in enumerate(test_queries, 1):
        print(f"Тест {i}/{len(test_queries)}")
        print(f"Запрос: {query}")
        print("-" * 80)
        
        # Поиск похожих документов
        results = vectorstore.similarity_search(query, k=3)
        
        for j, doc in enumerate(results, 1):
            print(f"\nРезультат {j}:")
            print(f"Источник: {doc.metadata.get('source', 'Unknown')}")
            print(f"Содержание (первые 200 символов):")
            print(doc.page_content[:200] + "...")
        
        print()
        print("=" * 80)
        print()


def main():
    """Основная функция"""
    
    # Создание индекса
    stats, vectorstore = build_vector_index(
        knowledge_base_path="knowledge_base",
        index_path="faiss_index",
        chunk_size=1000,
        chunk_overlap=200
    )
    
    # Тестирование
    test_queries = [
        "Что такое ContainerForge?",
        "Где находится штаб-квартира QuantumForge Software?",
        "Кто такой Eira Korhonen?",
        "Что такое OrchestraPod?",
        "Какой основной продукт компании?",
        "Как устроена архитектура платформы?",
        "Что такое Project Aurora?",
        "Какие технологии используются для хранения данных?",
        "Как работает процесс найма?",
        "Что делать при инциденте Severity 1?"
    ]
    
    test_index(vectorstore, test_queries)
    
    # Сохранение примеров запросов
    print("Сохранение примеров запросов...")
    examples = []
    
    for query in test_queries[:5]:  # Первые 5 для примера
        results = vectorstore.similarity_search(query, k=3)
        examples.append({
            "query": query,
            "results": [
                {
                    "source": doc.metadata.get("source", "Unknown"),
                    "content": doc.page_content[:300]
                }
                for doc in results
            ]
        })
    
    with open("faiss_index/search_examples.json", "w", encoding="utf-8") as f:
        json.dump(examples, f, indent=2, ensure_ascii=False)
    
    print("Примеры сохранены в faiss_index/search_examples.json")
    print()
    print("Готово!")


if __name__ == "__main__":
    main()
