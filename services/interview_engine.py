"""
Core interview engine managing the flow of the mock interview session.
"""
from typing import List, Optional, Dict, Any, Tuple
import uuid
import random

from models.interview_models import (
    InterviewSession, InterviewQuestion, UserResponse, EvaluationResult,
    Category, DifficultyLevel
)
from question_bank.seed_data import get_all_questions, get_questions_by_category
from services.gemini_service import GeminiService
from services.rag_service import RAGService
from services.evaluation_service import EvaluationService
from utils.display import (
    print_question, print_feedback, print_session_summary,
    print_separator, print_categories_progress, print_typing_indicator,
    print_user_input_prompt, print_info, print_error
)
from config import MAX_QUESTIONS_PER_SESSION, MIN_QUESTIONS_PER_CATEGORY


class InterviewEngine:
    """Manages the interview flow and state."""

    def __init__(self):
        self.gemini_service = GeminiService()
        self.evaluation_service = EvaluationService(self.gemini_service)
        try:
            self.rag_service = RAGService()
        except Exception as e:
            print_info(f"RAG service initialized without ChromaDB: {e}")
            self.rag_service = None
        self.session: Optional[InterviewSession] = None

    def create_session(
        self,
        candidate_name: str,
        job_role: str,
        categories: List[Category],
        custom_topics: Optional[List[str]] = None,
        programming_languages: Optional[List[str]] = None
    ) -> InterviewSession:
        """Create a new interview session."""
        self.session = InterviewSession(
            session_id=str(uuid.uuid4())[:8],
            candidate_name=candidate_name,
            job_role=job_role,
            selected_categories=categories,
            custom_topics=custom_topics or [],
            programming_languages=programming_languages or []
        )
        return self.session

    def get_next_question(self) -> Optional[InterviewQuestion]:
        """Get the next question for the interview."""
        if not self.session or not self.session.is_active:
            return None

        asked_ids = [q.question_id for q in self.session.questions_asked]
        all_questions = get_all_questions()

        # Filter by selected categories
        category_questions = [
            q for q in all_questions
            if q.category in self.session.selected_categories
        ]

        # Filter programming questions by selected languages
        if self.session.programming_languages:
            filtered = []
            for q in category_questions:
                if q.category == Category.PROGRAMMING and q.language:
                    if q.language.lower() in [l.lower() for l in self.session.programming_languages]:
                        filtered.append(q)
                else:
                    filtered.append(q)
            category_questions = filtered

        # Remove already asked questions
        available = [q for q in category_questions if q.question_id not in asked_ids]

        if not available:
            return None

        # Try adaptive selection using RAG + Gemini
        selected_question = self._select_adaptive_question(available)

        if not selected_question:
            selected_question = random.choice(available)

        # Add to session
        self.session.questions_asked.append(selected_question)
        return selected_question

    def _select_adaptive_question(
        self,
        available: List[InterviewQuestion]
    ) -> Optional[InterviewQuestion]:
        """Use AI and RAG to select the best next question adaptively."""
        if not self.session or not available:
            return None

        try:
            # Build performance summary for adaptive selection
            performance_summary = {
                "overall_score": self.session.total_score,
                "category_scores": self.session.category_scores,
                "questions_answered": len(self.session.questions_asked),
                "current_category_focus": self._get_weakest_category()
            }

            # If we have evaluations, use Gemini for adaptive selection
            if self.session.evaluations and self.gemini_service:
                available_ids = [q.question_id for q in available[:20]]  # Limit to 20

                suggestion = self.gemini_service.suggest_next_question(
                    job_role=self.session.job_role,
                    custom_topics=self.session.custom_topics,
                    performance_summary=performance_summary,
                    available_questions=available_ids
                )

                suggested_id = suggestion.get("question_id", "")
                if suggested_id:
                    matched = next(
                        (q for q in available if q.question_id == suggested_id),
                        None
                    )
                    if matched:
                        return matched

            # RAG-based selection
            if self.rag_service and available:
                query_parts = [
                    self.session.job_role,
                    *self.session.custom_topics,
                    *[c.value for c in self.session.selected_categories]
                ]
                query = " ".join(query_parts)

                similar = self.rag_service.get_similar_questions(
                    query=query,
                    n_results=3,
                    exclude_ids=[q.question_id for q in self.session.questions_asked]
                )

                if similar:
                    # Pick from similar questions that are in available list
                    available_set = {q.question_id for q in available}
                    for q in similar:
                        if q.question_id in available_set:
                            return q

            # Fallback: pick based on weakest category
            weakest_category = self._get_weakest_category()
            if weakest_category:
                cat_questions = [q for q in available if q.category.value == weakest_category]
                if cat_questions:
                    return random.choice(cat_questions)

            return None

        except Exception:
            return None

    def _get_weakest_category(self) -> Optional[str]:
        """Determine the weakest category based on scores."""
        if not self.session or not self.session.category_scores:
            return None

        scores = self.session.category_scores
        if not scores:
            return None

        # Find the category with the lowest score
        weakest = min(scores, key=scores.get)
        return weakest

    def process_response(self, response_text: str) -> EvaluationResult:
        """Process and evaluate a user's response."""
        if not self.session:
            raise ValueError("No active interview session.")

        current_question = self.session.questions_asked[-1]
        user_response = UserResponse(
            question_id=current_question.question_id,
            response_text=response_text
        )
        self.session.responses.append(user_response)

        # Evaluate the response
        evaluation = self.evaluation_service.evaluate_response(
            current_question,
            user_response
        )
        self.session.evaluations.append(evaluation)
        self.session.current_question_index += 1

        return evaluation

    def should_continue(self) -> bool:
        """Check if the interview should continue."""
        if not self.session:
            return False

        # Check max questions limit
        if len(self.session.questions_asked) >= MAX_QUESTIONS_PER_SESSION:
            return False

        # Check if we've asked enough questions per category
        total = len(self.session.questions_asked)
        if total >= MIN_QUESTIONS_PER_CATEGORY * len(self.session.selected_categories):
            # Optional: stop if performance is consistently strong
            if total >= 5 and self.session.total_score >= 8.5:
                return False

        return True

    def display_question(self, question: InterviewQuestion, q_num: int, total: int):
        """Display a question to the user."""
        print_question(
            question_text=question.question_text,
            question_num=q_num,
            category=question.category.value,
            difficulty=question.difficulty.value,
            hint=question.hint,
            total=total
        )

    def display_evaluation(self, evaluation: EvaluationResult):
        """Display the evaluation feedback."""
        print_feedback(
            score=evaluation.score,
            strengths=evaluation.strengths,
            improvements=evaluation.areas_for_improvement,
            suggested_answer=evaluation.suggested_answer
        )

    def display_progress(self):
        """Display current progress."""
        if self.session:
            print_categories_progress(self.session.category_scores)

    def end_session(self) -> Dict[str, Any]:
        """End the interview and generate summary."""
        if not self.session:
            return {}

        self.session.is_active = False
        self.session.end_time = __import__('datetime').datetime.now()

        # Generate summary
        summary = self.evaluation_service.generate_session_summary(self.session)
        print_session_summary(summary)

        return summary
