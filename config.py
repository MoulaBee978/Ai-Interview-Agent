
"""
Configuration module for AI Interview Preparation Agent.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-2.0-flash"  # Fast model for interview responses
GEMINI_EMBEDDING_MODEL = "text-embedding-004"

# Application Settings
MAX_QUESTIONS_PER_SESSION = 15
MIN_QUESTIONS_PER_CATEGORY = 3
FEEDBACK_SCORE_THRESHOLD = 5.0  # Below this = needs improvement

# Interview Categories
CATEGORIES = {
    "HR": {
        "name": "HR Interview",
        "description": "Behavioral, situational, and general HR questions",
        "icon": "👔"
    },
    "PROGRAMMING": {
        "name": "Programming Interview",
        "description": "Technical coding and programming concepts across multiple languages",
        "icon": "💻"
    },
    "APTITUDE": {
        "name": "Aptitude Test",
        "description": "Logical reasoning, quantitative, and verbal aptitude",
        "icon": "🧠"
    },
    "COMMUNICATION": {
        "name": "Communication Skills",
        "description": "Verbal, written, and interpersonal communication",
        "icon": "💬"
    }
}

# Supported Programming Languages
PROGRAMMING_LANGUAGES = [
    "Python", "JavaScript", "TypeScript", "Java", "C#",
    "C++", "Go", "Rust", "Kotlin", "Swift",
    "PHP", "Ruby", "Scala", "Dart", "SQL"
]

# ChromaDB Settings
CHROMA_PERSIST_DIR = "chroma_db"
COLLECTION_NAME = "interview_questions"

