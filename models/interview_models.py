"""
Data models for the Interview Preparation Agent.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


class Category(str, Enum):
    """Interview categories."""
    HR = "HR"
    PROGRAMMING = "PROGRAMMING"
    APTITUDE = "APTITUDE"
    COMMUNICATION = "COMMUNICATION"


class DifficultyLevel(str, Enum):
    """Question difficulty levels."""
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


@dataclass
class InterviewQuestion:
    """Represents a single interview question."""
    question_id: str
    category: Category
    question_text: str
    difficulty: DifficultyLevel
    expected_keywords: List[str] = field(default_factory=list)
    topic: str = ""
    language: Optional[str] = None  # Only for programming questions
    hint: str = ""


@dataclass
class UserResponse:
    """Represents a user's response to a question."""
    question_id: str
    response_text: str
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class EvaluationResult:
    """Represents the evaluation of a user's response."""
    question_id: str
    score: float  # 1-10
    feedback: str
    strengths: List[str] = field(default_factory=list)
    areas_for_improvement: List[str] = field(default_factory=list)
    suggested_answer: str = ""


@dataclass
class InterviewSession:
    """Maintains the state of an interview session."""
    session_id: str
    candidate_name: str
    job_role: str
    selected_categories: List[Category]
    custom_topics: List[str] = field(default_factory=list)
    programming_languages: List[str] = field(default_factory=list)
    questions_asked: List[InterviewQuestion] = field(default_factory=list)
    responses: List[UserResponse] = field(default_factory=list)
    evaluations: List[EvaluationResult] = field(default_factory=list)
    current_question_index: int = 0
    is_active: bool = True
    start_time: datetime = field(default_factory=datetime.now)
    end_time: Optional[datetime] = None

    @property
    def total_score(self) -> float:
        """Calculate the average score across all evaluations."""
        if not self.evaluations:
            return 0.0
        return sum(e.score for e in self.evaluations) / len(self.evaluations)

    @property
    def category_scores(self) -> Dict[str, float]:
        """Get average scores per category."""
        scores: Dict[str, List[float]] = {}
        for eval_result in self.evaluations:
            question = next(
                (q for q in self.questions_asked if q.question_id == eval_result.question_id),
                None
            )
            if question:
                cat = question.category.value
                if cat not in scores:
                    scores[cat] = []
                scores[cat].append(eval_result.score)
        
        return {
            cat: sum(s)/len(s) for cat, s in scores.items()
        } if scores else {}

    def generate_summary(self) -> Dict[str, Any]:
        """Generate a comprehensive session summary."""
        return {
            "candidate_name": self.candidate_name,
            "job_role": self.job_role,
            "categories": [c.value for c in self.selected_categories],
            "total_questions": len(self.questions_asked),
            "overall_score": round(self.total_score, 1),
            "category_scores": {k: round(v, 1) for k, v in self.category_scores.items()},
            "duration_minutes": round((datetime.now() - self.start_time).total_seconds() / 60, 1),
            "evaluations": [
                {
                    "question": q.question_text[:100] + "...",
                    "score": e.score,
                    "feedback": e.feedback[:200] + "..."
                }
                for q, e in zip(self.questions_asked, self.evaluations)
            ]
        }

