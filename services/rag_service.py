"""
RAG (Retrieval-Augmented Generation) service using ChromaDB.
Indexes and retrieves interview questions based on context.
Uses Gemini embeddings instead of default sentence-transformers to avoid ONNX downloads.
"""
from typing import List, Optional, Dict, Any
import os
import warnings

from config import CHROMA_PERSIST_DIR, COLLECTION_NAME, GEMINI_API_KEY
from models.interview_models import InterviewQuestion, Category, DifficultyLevel
from question_bank.seed_data import get_all_questions

# Suppress ChromaDB telemetry warnings
os.environ["CHROMA_TELEMETRY_ENABLED"] = "false"
os.environ["CHROMA_SKIP_PROMPT"] = "true"
os.environ["CHROMA_DISABLE_TELEMETRY"] = "true"

try:
    import chromadb
    from chromadb.config import Settings as ChromaSettings
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False


class GeminiEmbeddingFunction:
    """Custom embedding function using Gemini's embedding API."""
    
    def __init__(self):
        self.client = None
        try:
            from google import genai
            self.client = genai.Client(api_key=GEMINI_API_KEY)
        except Exception:
            pass
    
    def __call__(self, input: List[str]) -> List[List[float]]:
        """Generate embeddings for a list of texts using Gemini."""
        if not self.client:
            # Fallback: return zero vectors if Gemini is unavailable
            return [[0.0] * 768 for _ in range(len(input))]
        
        try:
            result = self.client.models.embed_content(
                model="text-embedding-004",
                contents=input
            )
            return [e.values for e in result.embeddings]
        except Exception:
            return [[0.0] * 768 for _ in range(len(input))]


class RAGService:
    """Service for RAG-based question retrieval."""

    def __init__(self, persist_directory: str = CHROMA_PERSIST_DIR):
        self.persist_directory = persist_directory
        self.client = None
        self.collection = None
        self.questions: List[InterviewQuestion] = []
        self._initialize()

    def _initialize(self):
        """Initialize ChromaDB and seed data."""
        if not CHROMA_AVAILABLE:
            raise ImportError(
                "chromadb is not installed. Please run: pip install chromadb"
            )

        # Load all questions
        self.questions = get_all_questions()

        # Initialize ChromaDB client with telemetry disabled
        try:
            self.client = chromadb.PersistentClient(
                path=self.persist_directory,
                settings=ChromaSettings(
                    anonymized_telemetry=False,
                    chroma_db_impl="duckdb+parquet",
                )
            )

            # Use Gemini embedding function to avoid ONNX model download
            embedding_function = GeminiEmbeddingFunction()

            # Create or get collection
            try:
                self.collection = self.client.get_collection(
                    COLLECTION_NAME,
                    embedding_function=embedding_function
                )
            except ValueError:
                self.collection = self.client.create_collection(
                    COLLECTION_NAME,
                    embedding_function=embedding_function
                )
                self._seed_collection()
                
        except Exception as e:
            warnings.warn(f"ChromaDB initialization failed (will use keyword fallback): {e}")
            self.client = None
            self.collection = None

    def _seed_collection(self):
        """Seed the ChromaDB collection with all questions."""
        if not self.collection:
            return

        documents = []
        metadatas = []
        ids = []

        for q in self.questions:
            # Create a searchable document from question data
            doc_text = f"{q.category.value} {q.topic} {q.difficulty.value} "
            doc_text += f"{q.question_text} "
            doc_text += f"{' '.join(q.expected_keywords)}"
            if q.language:
                doc_text += f" {q.language}"

            documents.append(doc_text)

            metadatas.append({
                "question_id": q.question_id,
                "category": q.category.value,
                "difficulty": q.difficulty.value,
                "topic": q.topic,
                "language": q.language or "",
                "question_text": q.question_text,
                "hint": q.hint
            })

            ids.append(q.question_id)

        if documents:
            try:
                self.collection.add(
                    documents=documents,
                    metadatas=metadatas,
                    ids=ids
                )
            except Exception as e:
                warnings.warn(f"Seeding ChromaDB failed: {e}")

    def get_similar_questions(
        self,
        query: str,
        n_results: int = 5,
        category: Optional[Category] = None,
        difficulty: Optional[DifficultyLevel] = None,
        language: Optional[str] = None,
        exclude_ids: Optional[List[str]] = None
    ) -> List[InterviewQuestion]:
        """
        Retrieve the most relevant questions based on the query.
        Falls back to keyword matching if ChromaDB is unavailable.
        """
        if self.collection:
            try:
                return self._chroma_search(query, n_results, category, difficulty, language, exclude_ids)
            except Exception:
                pass
        
        return self._fallback_search(query, category, difficulty, language, exclude_ids, n_results)

    def _chroma_search(
        self,
        query: str,
        n_results: int = 5,
        category: Optional[Category] = None,
        difficulty: Optional[DifficultyLevel] = None,
        language: Optional[str] = None,
        exclude_ids: Optional[List[str]] = None
    ) -> List[InterviewQuestion]:
        """Search using ChromaDB vector similarity."""
        where_filters = {}
        if category:
            where_filters["category"] = category.value
        if difficulty:
            where_filters["difficulty"] = difficulty.value
        if language:
            where_filters["language"] = language

        results = self.collection.query(
            query_texts=[query],
            n_results=n_results * 3,
            where=where_filters if where_filters else None
        )

        if not results or not results.get('ids'):
            return []

        matched_questions = []
        seen_ids = set()
        exclude_set = set(exclude_ids or [])

        for i, qid in enumerate(results['ids'][0]):
            if qid in seen_ids or qid in exclude_set:
                continue
            seen_ids.add(qid)

            question = next(
                (q for q in self.questions if q.question_id == qid),
                None
            )
            if question:
                matched_questions.append(question)

            if len(matched_questions) >= n_results:
                break

        return matched_questions

    def _fallback_search(
        self,
        query: str,
        category: Optional[Category] = None,
        difficulty: Optional[DifficultyLevel] = None,
        language: Optional[str] = None,
        exclude_ids: Optional[List[str]] = None,
        n_results: int = 5
    ) -> List[InterviewQuestion]:
        """Fallback keyword-based search when ChromaDB is unavailable."""
        filtered = self.questions.copy()
        exclude_set = set(exclude_ids or [])

        if category:
            filtered = [q for q in filtered if q.category == category]
        if difficulty:
            filtered = [q for q in filtered if q.difficulty == difficulty]
        if language:
            filtered = [q for q in filtered if q.language and q.language.lower() == language.lower()]
        if exclude_ids:
            filtered = [q for q in filtered if q.question_id not in exclude_set]

        query_lower = query.lower()
        query_words = set(query_lower.split())

        scored = []
        for q in filtered:
            score = 0
            text = f"{q.question_text} {q.topic} {' '.join(q.expected_keywords)}".lower()
            for word in query_words:
                if word in text:
                    score += 1
            scored.append((score, q))

        scored.sort(key=lambda x: -x[0])
        return [q for _, q in scored[:n_results]]

    def get_questions_by_category(
        self,
        category: Category,
        difficulty: Optional[DifficultyLevel] = None
    ) -> List[InterviewQuestion]:
        """Get all questions for a specific category."""
        filtered = [q for q in self.questions if q.category == category]
        if difficulty:
            filtered = [q for q in filtered if q.difficulty == difficulty]
        return filtered

    def get_question_by_id(self, question_id: str) -> Optional[InterviewQuestion]:
        """Get a specific question by its ID."""
        return next(
            (q for q in self.questions if q.question_id == question_id),
            None
        )

    def get_categories_summary(self) -> Dict[str, int]:
        """Get count of questions per category."""
        summary = {}
        for q in self.questions:
            cat = q.category.value
            summary[cat] = summary.get(cat, 0) + 1
        return summary

    def close(self):
        """Cleanup resources."""
        if self.client:
            self.collection = None
            self.client = None
