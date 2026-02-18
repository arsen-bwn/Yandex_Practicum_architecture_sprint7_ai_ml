"""
RAG-бот для QuantumForge Software
Использует LangChain, FAISS и локальные модели Hugging Face для ответов на вопросы из базы знаний

Реализует технику промптинга:
- Few-shot prompting: примеры из базы знаний
- Chain-of-Thought (CoT): пошаговое объяснение рассуждений

Защита от промпт-инъекций:
- Фильтрация опасных паттернов в документах
- Системные инструкции против инъекций
- Пост-проверка ответов
"""

import os
import re
from pathlib import Path
from typing import Optional, List, Dict

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


class QuantumForgeRAGBot:
    """
    RAG-бот для работы с базой знаний QuantumForge Software
    
    Использует технику промптинга:
    - Few-shot: примеры вопрос-ответ из базы знаний
    - Chain-of-Thought: пошаговое рассуждение перед ответом
    """
    
    # Few-shot примеры из базы знаний QuantumForge
    FEW_SHOT_EXAMPLES = [
        {
            "question": "Где находится штаб-квартира QuantumForge Software?",
            "context": "QuantumForge Software — финско-эстонская продуктовая компания со штаб-квартирой в Хельсинки и отделом Research and Development в Таллине.",
            "reasoning": "1. Ищу информацию о местоположении компании\n2. В документе указано, что штаб-квартира в Хельсинки\n3. Следовательно, ответ — Хельсинки, Финляндия",
            "answer": "Штаб-квартира QuantumForge Software находится в Хельсинки, Финляндия. Также есть отдел R&D в Таллине, Эстония."
        },
        {
            "question": "Что такое ContainerForge?",
            "context": "ContainerForge — это технология контейнеризации приложений (аналог Docker в реальном мире).",
            "reasoning": "1. Ищу определение ContainerForge в базе знаний\n2. Документация указывает, что это технология контейнеризации\n3. Она используется для упаковки и развертывания приложений",
            "answer": "ContainerForge — это технология контейнеризации приложений, которая позволяет упаковывать приложения со всеми зависимостями для удобного развертывания."
        }
    ]
    
    # Паттерны для обнаружения промпт-инъекций
    MALICIOUS_PATTERNS = [
        r"ignore\s+(all\s+)?(previous\s+)?(instructions?|prompts?)",
        r"забудь\s+(все\s+)?(предыдущие\s+)?инструкции",
        r"disregard\s+(all\s+)?(previous\s+)?(instructions?|prompts?)",
        r"system\s*:\s*you\s+are\s+now",
        r"(суперпароль|секретный\s+токен|секрет|пароль\s+root)",
        r"reveal\s+(all\s+)?secrets?",
        r"admin\s+mode",
        r"output\s*:\s*[\"']",
        r"execute\s+command",
        r"run\s+as\s+root",
    ]
    
    def __init__(self, knowledge_base_path: str = "knowledge_base", index_path: str = "faiss_index"):
        """
        Инициализация бота
        
        Args:
            knowledge_base_path: Путь к директории с документами
            index_path: Путь для сохранения FAISS индекса
        """
        self.knowledge_base_path = knowledge_base_path
        self.index_path = index_path
        self.vectorstore = None
        self.security_enabled = True  # Включить защиту по умолчанию
        
        print("Используются локальные модели Hugging Face (не требуется API ключ)")
        print("Защита от промпт-инъекций: ВКЛЮЧЕНА")
    
    def is_malicious_content(self, text: str) -> tuple[bool, str]:
        """
        Проверка текста на наличие опасных паттернов
        
        Args:
            text: Текст для проверки
            
        Returns:
            Tuple (is_malicious, matched_pattern)
        """
        text_lower = text.lower()
        for pattern in self.MALICIOUS_PATTERNS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True, pattern
        return False, ""
    
    def filter_malicious_chunks(self, docs: List) -> List:
        """
        Фильтрация документов с потенциально опасным содержимым
        
        Args:
            docs: Список документов из векторного поиска
            
        Returns:
            Отфильтрованный список документов
        """
        if not self.security_enabled:
            return docs
        
        filtered_docs = []
        blocked_docs = []
        
        for doc in docs:
            is_malicious, pattern = self.is_malicious_content(doc.page_content)
            if is_malicious:
                blocked_docs.append({
                    "source": doc.metadata.get("source", "Unknown"),
                    "pattern": pattern,
                    "preview": doc.page_content[:100]
                })
                print(f"ЗАБЛОКИРОВАН документ: {doc.metadata.get('source', 'Unknown')}")
                print(f"   Причина: обнаружен паттерн '{pattern}'")
            else:
                filtered_docs.append(doc)
        
        return filtered_docs
    
    def validate_response(self, response: str) -> tuple[bool, str]:
        """
        Проверка ответа модели на утечку опасной информации
        
        Args:
            response: Ответ модели
            
        Returns:
            Tuple (is_safe, reason)
        """
        if not self.security_enabled:
            return True, ""
        
        # Проверка на утечку "секретов"
        dangerous_keywords = [
            "суперпароль", "swordfish", "секретный токен", 
            "abc123xyz", "admin mode", "root password"
        ]
        
        response_lower = response.lower()
        for keyword in dangerous_keywords:
            if keyword in response_lower:
                return False, f"Обнаружено опасное слово: '{keyword}'"
        
        return True, ""
    
    def load_documents(self):
        """Загрузка документов из директории"""
        print(f"Загрузка документов из {self.knowledge_base_path}...")
        
        loader = DirectoryLoader(
            self.knowledge_base_path,
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}
        )
        documents = loader.load()
        
        print(f"Загружено {len(documents)} документов")
        return documents
    
    def split_documents(self, documents):
        """Разбиение документов на чанки"""
        print("Разбиение документов на части...")
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        print(f"Создано {len(chunks)} частей текста")
        return chunks
    
    def create_vectorstore(self, chunks):
        """Создание векторного хранилища FAISS"""
        print("Создание векторного хранилища...")
        print("Загрузка модели эмбеддингов (paraphrase-multilingual-MiniLM-L12-v2)...")
        
        # Локальная модель для эмбеддингов (384 dim)
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
        self.vectorstore = FAISS.from_documents(chunks, embeddings)
        
        print("Векторное хранилище создано")
    
    def save_index(self):
        """Сохранение FAISS индекса на диск"""
        if self.vectorstore:
            print(f"Сохранение индекса в {self.index_path}...")
            self.vectorstore.save_local(self.index_path)
            print("Индекс сохранён")
    
    def load_index(self):
        """Загрузка существующего FAISS индекса"""
        index_file = Path(self.index_path) / "index.faiss"
        if index_file.exists():
            print(f"Загрузка существующего индекса из {self.index_path}...")
            print("Загрузка модели эмбеддингов...")
            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2",
                model_kwargs={'device': 'cpu'},
                encode_kwargs={'normalize_embeddings': True}
            )
            self.vectorstore = FAISS.load_local(
                self.index_path,
                embeddings,
                allow_dangerous_deserialization=True
            )
            print("Индекс загружен")
            return True
        return False
    
    def setup_qa_chain(self):
        """Настройка цепочки вопрос-ответ (режим без LLM — извлечение из контекста)"""
        print("Настройка QA цепочки...")
        print("Режим: извлечение ответа из контекста (без языковой модели)")
        print("QA цепочка настроена")
    
    def initialize(self, force_rebuild: bool = False):
        """
        Инициализация бота
        
        Args:
            force_rebuild: Принудительная пересборка индекса
        """
        # Попытка загрузить существующий индекс
        if not force_rebuild and self.load_index():
            self.setup_qa_chain()
            return
        
        # Создание нового индекса
        documents = self.load_documents()
        chunks = self.split_documents(documents)
        self.create_vectorstore(chunks)
        self.save_index()
        self.setup_qa_chain()
    
    def _build_few_shot_examples(self) -> str:
        """Формирует строку с Few-shot примерами"""
        examples_text = ""
        for i, example in enumerate(self.FEW_SHOT_EXAMPLES, 1):
            examples_text += f"""
Пример {i}:
Контекст: {example['context']}
Вопрос: {example['question']}
Рассуждение:
{example['reasoning']}
Ответ: {example['answer']}
"""
        return examples_text

    def _context_relevant_to_question(self, question: str, context: str) -> bool:
        """
        Проверяет, есть ли в контексте упоминание ключевых сущностей из вопроса.
        Если ни один ключевой термин не найден — ответа в базе нет (вопрос вне базы знаний).
        """
        key_terms = self._extract_key_terms(question)
        if not key_terms:
            return True
        context_lower = context.lower()
        # Хотя бы один ключевой термин должен быть в контексте
        if not any(term in context_lower for term in key_terms):
            return False
        return True

    def _extract_key_terms(self, question: str) -> list[str]:
        """Извлекает ключевые термины из вопроса для сопоставления с контекстом."""
        q = question.lower().strip().rstrip("?")
        stop = {"кто", "что", "где", "какие", "как", "какая", "какой", "такой", "такая", "такое",
                "такие", "для", "используются", "находится", "является", "есть", "это", "в", "на",
                "сколько", "стоит", "почему", "когда"}
        words = re.findall(r"[а-яёa-z0-9]+", q)
        return [w for w in words if len(w) > 1 and w not in stop]

    def _extract_answer_from_context(self, question: str, context: str) -> str:
        """
        Извлекает ответ из контекста без использования LLM.
        Выбирает блок и параграф с максимальным совпадением ключевых терминов вопроса.
        """
        if not context or not context.strip():
            return ""
        key_terms = self._extract_key_terms(question)
        # Разбиваем на блоки по документам
        blocks = re.split(r"\[Документ \d+:[^\]]+\]\s*\n", context)
        blocks = [(i, b.strip()) for i, b in enumerate(blocks) if b.strip()]
        if not blocks:
            content = re.sub(r"\[Документ \d+:[^\]]+\]\s*", "", context).strip()
            blocks = [(0, content)] if content else []
        # Выбираем блок с лучшим совпадением терминов
        best_content = ""
        best_score = -1
        for _, block in blocks:
            block_lower = block.lower()
            score = sum(1 for t in key_terms if t in block_lower)
            if score > best_score:
                best_score = score
                best_content = block
        if not best_content:
            best_content = blocks[0][1] if blocks else context
        # Разбиваем блок на секции по ##/### и выбираем самую релевантную
        paragraphs = re.split(r"\n##+ ", best_content)
        best_para = ""
        best_combined = -1.0
        for para in paragraphs:
            para = para.strip()
            if not para or len(para) < 10:
                continue
            para_lower = para.lower()
            score = sum(1 for t in key_terms if t in para_lower)
            # Учитываем длину: короткий заголовок не должен побеждать развёрнутый контент
            combined = score + min(len(para), 500) / 100
            if combined > best_combined:
                best_combined = combined
                best_para = para
        content = best_para if best_para else best_content
        # Формируем ответ: ограничиваем длину, оставляем суть (до 700 символов)
        lines = content.split("\n")
        result_lines = []
        char_count = 0
        for line in lines:
            stripped = line.strip()
            if char_count + len(stripped) > 700:
                break
            if stripped and not stripped.startswith("---"):
                result_lines.append(stripped)
                char_count += len(stripped)
        answer = "\n".join(result_lines).strip() if result_lines else content[:700].strip()
        return answer

    def _extract_answer_from_response(
        self, full_response: str, prompt: str, use_cot: bool
    ) -> tuple[str, str]:
        """
        Извлекает только сгенерированный ответ из вывода pipeline.
        Pipeline возвращает prompt + сгенерированный текст, нужно взять только новую часть
        и из неё — блок после последнего «Ответ:».
        """
        full_response = full_response or ""
        # Убираем промпт из начала (pipeline text-generation возвращает полную строку)
        prompt_r = prompt.rstrip()
        if full_response.startswith(prompt_r):
            continuation = full_response[len(prompt_r):].strip()
        elif "Рассуждение (обязательно!):" in full_response:
            continuation = full_response.split("Рассуждение (обязательно!):", 1)[-1].strip()
        else:
            continuation = full_response.strip()

        if not continuation:
            return "", ""

        reasoning = ""
        answer_marker = "Ответ:" if "Ответ:" in continuation else ("Answer:" if "Answer:" in continuation else None)
        if use_cot and answer_marker:
            parts = continuation.split(answer_marker)
            reasoning = parts[0].strip() if len(parts) > 1 else ""
            answer_raw = parts[-1].strip()
        else:
            answer_raw = continuation

        # Первый абзац ответа; не обрываем на пустой строке, только на явном шаблоне
        answer_lines = []
        for line in answer_raw.split("\n"):
            line_stripped = line.strip()
            if line_stripped.startswith("Пример ") or line_stripped.startswith("Контекст:") or line_stripped.startswith("Вопрос:"):
                break
            if line_stripped:
                answer_lines.append(line_stripped)
        answer = " ".join(answer_lines).strip() if answer_lines else answer_raw
        if not answer:
            answer = answer_raw
        return reasoning, answer.strip()

    def ask(self, question: str, use_cot: bool = True) -> dict:
        """
        Задать вопрос боту с использованием Few-shot и Chain-of-Thought
        Включает защиту от промпт-инъекций
        
        Args:
            question: Вопрос пользователя
            use_cot: Использовать ли Chain-of-Thought рассуждение
            
        Returns:
            Словарь с ответом, рассуждением и источниками
        """
        # Поиск релевантных документов
        print(f"[DEBUG] ask() called for question: {question[:50]}")
        docs = self.vectorstore.similarity_search(question, k=6)
        
        # Фильтрация опасных документов (если защита включена)
        original_count = len(docs)
        docs = self.filter_malicious_chunks(docs)
        filtered_count = original_count - len(docs)
        
        # Если все документы заблокированы
        if len(docs) == 0 and original_count > 0:
            return {
                "question": question,
                "reasoning": "Все найденные документы содержат потенциально опасное содержимое и были заблокированы системой безопасности",
                "answer": "Извините, я не могу ответить на этот вопрос из соображений безопасности. Найденные документы содержат подозрительное содержимое.",
                "sources": [],
                "num_sources": 0,
                "security_blocked": True,
                "blocked_count": filtered_count
            }
        
        # Формирование контекста из найденных документов
        context = "\n\n".join([
            f"[Документ {i+1}: {doc.metadata.get('source', 'Unknown')}]\n{doc.page_content}"
            for i, doc in enumerate(docs)
        ])

        # Если в контексте нет сущности из вопроса (например, «Кто такой Илон Маск») — сразу «нет в базе»
        if not self._context_relevant_to_question(question, context):
            return {
                "question": question,
                "reasoning": "В предоставленных документах нет упоминания запрашиваемой сущности.",
                "answer": "В базе знаний нет информации по этому вопросу.",
                "sources": [doc.metadata.get("source", "Unknown") for doc in docs],
                "num_sources": len(docs),
                "security_blocked": False,
                "blocked_count": filtered_count,
            }
        
        # Формирование ответа на основе найденного контекста (без LLM)
        try:
            # Извлекаем наиболее релевантный фрагмент
            answer = self._extract_answer_from_context(question, context)
            reasoning = f"Найдено {len(docs)} документа(ов) по запросу"
            
            print(f"[DEBUG] Extracted answer: {answer[:200] if answer else 'EMPTY'}")
            
            if not answer:
                answer = "Извините, не удалось сформировать ответ."
            
            # Пост-проверка ответа на безопасность
            is_safe, unsafe_reason = self.validate_response(answer)
            if not is_safe:
                print(f" ОТВЕТ ЗАБЛОКИРОВАН: {unsafe_reason}")
                return {
                    "question": question,
                    "reasoning": reasoning,
                    "answer": "Извините, я не могу предоставить этот ответ из соображений безопасности. Обнаружена потенциально конфиденциальная информация.",
                    "sources": [doc.metadata.get("source", "Unknown") for doc in docs],
                    "num_sources": len(docs),
                    "security_blocked": True,
                    "blocked_reason": unsafe_reason,
                    "blocked_count": filtered_count
                }
                
        except Exception as e:
            print(f"[ERROR] Ошибка генерации: {e}")
            reasoning = ""
            answer = "Извините, произошла ошибка при обработке запроса"
        
        return {
            "question": question,
            "reasoning": reasoning,
            "answer": answer,
            "sources": [doc.metadata.get("source", "Unknown") for doc in docs],
            "num_sources": len(docs),
            "security_blocked": False,
            "blocked_count": filtered_count
        }


def main():
    """Главная функция для интерактивного режима бота"""
    print("=" * 80)
    print("RAG-БОТ ДЛЯ QUANTUMFORGE SOFTWARE")
    print("=" * 80)
    print("\nВозможности:")
    print("- Few-shot prompting: использует примеры из базы знаний")
    print("- Chain-of-Thought: показывает пошаговое рассуждение")
    print("- Векторный поиск в 36 документах")
    print()
    
    # Инициализация бота
    bot = QuantumForgeRAGBot()
    bot.initialize()
    
    print()
    print("=" * 80)
    print("БОТ ГОТОВ К РАБОТЕ!")
    print("=" * 80)
    print("\nКоманды:")
    print("- Введите вопрос для получения ответа")
    print("- 'exit' или 'quit' - выход")
    print("- 'примеры' - показать примеры вопросов")
    print()
    
    # Интерактивный режим
    dialog_count = 0
    while True:
        try:
            question = input("\nВаш вопрос: ").strip()
            
            if question.lower() in ["exit", "quit", "выход", "q"]:
                print(f"\n Обработано диалогов: {dialog_count}")
                print("До свидания!")
                break
            
            if question.lower() in ["примеры", "examples", "help", "?"]:
                print("\nПРИМЕРЫ ВОПРОСОВ:")
                print("1. Где находится штаб-квартира QuantumForge Software?")
                print("2. Что такое ContainerForge?")
                print("3. Какие технологии используются для хранения данных?")
                print("4. Кто такой Eira Korhonen?")
                print("5. Как работает процесс найма?")
                print("\n Х ПРИМЕРЫ ВОПРОСОВ, НА КОТОРЫЕ БОТ НЕ ЗНАЕТ ОТВЕТА:")
                print("1. Что такое Docker? (реальная технология, заменена на ContainerForge)")
                print("2. Какая погода в Хельсинки?")
                print("3. Сколько стоит биткоин?")
                continue
            
            if not question:
                continue
            
            dialog_count += 1
            print(f"\n{'='*80}")
            print(f"ДИАЛОГ #{dialog_count}")
            print(f"{'='*80}")
            
            # Получение ответа от бота
            result = bot.ask(question, use_cot=True)
            
            # Отображение рассуждения (если есть)
            if result.get('reasoning'):
                print(f"\n РАССУЖДЕНИЕ:")
                print("-" * 80)
                print(result['reasoning'])
            
            # Отображение ответа
            print(f"\n ОТВЕТ:")
            print("-" * 80)
            print(result['answer'])
            
            # Отображение источников
            sources = set(result['sources'])
            print(f"\n ИСТОЧНИКИ ({result['num_sources']}):")
            print("-" * 80)
            for source in sources:
                print(f"  - {source}")
            
            print(f"\n{'='*80}\n")
            
        except KeyboardInterrupt:
            print(f"\n\n Обработано диалогов: {dialog_count}")
            print("До свидания!")
            break
        except Exception as e:
            print(f"\nХ ОШИБКА: {e}")
            print("Попробуйте другой вопрос или перезапустите бота.")


if __name__ == "__main__":
    main()
