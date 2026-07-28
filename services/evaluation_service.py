"""
Evaluation service for scoring and providing feedback on interview responses.
"""
from typing import List, Dict, Any, Optional, Tuple
from models.interview_models import (
    InterviewQuestion, UserResponse, EvaluationResult,
    InterviewSession, Category
)
from services.gemini_service import GeminiService
from config import FEEDBACK_SCORE_THRESHOLD


class EvaluationService:
    """Service for evaluating candidate responses."""

    def __init__(self, gemini_service: GeminiService):
        self.gemini_service = gemini_service

    def evaluate_response(
        self,
        question: InterviewQuestion,
        response: UserResponse
    ) -> EvaluationResult:
        """Evaluate a single response using Gemini AI."""
        try:
            evaluation = self.gemini_service.evaluate_response(
                question=question.question_text,
                response=response.response_text,
                difficulty=question.difficulty.value,
                category=question.category.value,
                expected_keywords=question.expected_keywords
            )

            score = evaluation.get("score", 5.0)
            strengths = evaluation.get("strengths", [])
            improvements = evaluation.get("areas_for_improvement", [])
            suggested_answer = evaluation.get("suggested_answer", "")
            feedback = evaluation.get("feedback", "Response evaluated.")

            # Ensure score is within range
            score = max(1.0, min(10.0, float(score)))

            return EvaluationResult(
                question_id=question.question_id,
                score=score,
                feedback=feedback,
                strengths=strengths,
                areas_for_improvement=improvements,
                suggested_answer=suggested_answer
            )

        except Exception as e:
            # Fallback evaluation if AI fails
            return self._fallback_evaluation(question, response)

    def _fallback_evaluation(
        self,
        question: InterviewQuestion,
        response: UserResponse
    ) -> EvaluationResult:
        """Simple fallback evaluation when AI is unavailable."""
        response_text = response.response_text.lower()
        keyword_matches = sum(
            1 for kw in question.expected_keywords
            if kw.lower() in response_text
        )

        # Calculate score based on keyword coverage
        total_keywords = len(question.expected_keywords)
        score = (keyword_matches / max(total_keywords, 1)) * 10
        score = max(1.0, min(10.0, score))

        strengths = []
        improvements = []

        if keyword_matches > 0:
            strengths.append(f"Addressed {keyword_matches} key concepts related to the question")
        else:
            improvements.append("Try to include specific keywords and concepts relevant to the question")

        if len(response_text.split()) < 10:
            improvements.append("Provide a more detailed and comprehensive response")
        elif len(response_text.split()) > 50:
            strengths.append("Provided a thorough and detailed response")
        else:
            strengths.append("Response was appropriately detailed")

        return EvaluationResult(
            question_id=question.question_id,
            score=round(score, 1),
            feedback=f"Response evaluated based on coverage of {keyword_matches}/{total_keywords} expected key concepts.",
            strengths=strengths,
            areas_for_improvement=improvements,
            suggested_answer="A good response would address the key aspects of the question with specific examples and clear structure."
        )

    def generate_session_summary(
        self,
        session: InterviewSession
    ) -> Dict[str, Any]:
        """Generate a comprehensive summary for the entire session."""
        summary = session.generate_summary()

        # Get AI-generated summary text
        try:
            ai_summary = self.gemini_service.generate_final_summary(summary)
            summary["ai_feedback"] = ai_summary
        except Exception:
            summary["ai_feedback"] = self._generate_fallback_summary(session)

        return summary

    def _generate_fallback_summary(
        self,
        session: InterviewSession
    ) -> str:
        """Generate a basic summary when AI is unavailable."""
        total = len(session.evaluations)
        avg_score = session.total_score

        lines = [
            f"📊 Interview Summary for {session.candidate_name}",
            f"",
            f"Job Role: {session.job_role}",
            f"Questions Attempted: {total}",
            f"Overall Score: {avg_score:.1f}/10",
            f"",
            "Category Performance:",
        ]

        for cat, score in session.category_scores.items():
            status = "✅ Strong" if score >= 7 else "⚠️  Developing" if score >= 5 else "🔴 Needs Work"
            lines.append(f"  • {cat}: {score:.1f}/10 - {status}")

        lines.extend([
            "",
            "Recommendations:",
        ])

        # Generate recommendations based on scores
        for cat, score in session.category_scores.items():
            if score < FEEDBACK_SCORE_THRESHOLD:
                lines.append(f"  • Focus on improving {cat} skills")

        if avg_score < 7:
            lines.append("  • Practice with more mock interviews regularly")
            lines.append("  • Review fundamental concepts in weaker areas")
        else:
            lines.append("  • Continue practicing to maintain your strong performance")
            lines.append("  • Focus on refining your communication style")

        return "\n".join(lines)

    def get_improvement_areas(
        self,
        session: InterviewSession
    ) -> List[Tuple[str, float]]:
        """Identify top areas for improvement based on scores."""
        cat_scores = session.category_scores
        sorted_cats = sorted(cat_scores.items(), key=lambda x: x[1])
        return sorted_cats  # Weakest first
