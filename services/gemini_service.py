"""
Gemini API integration service.
Handles all communication with Google Gemini API.
"""
import json
from typing import List, Dict, Any, Optional
import time

from config import GEMINI_API_KEY, GEMINI_MODEL

# Check if google-genai is available
try:
    from google import genai
    from google.genai import types as genai_types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False


class GeminiService:
    """Service for interacting with Google Gemini API."""

    def __init__(self, api_key: str = GEMINI_API_KEY):
        self.api_key = api_key
        self.client = None
        self._initialize_client()

    def _initialize_client(self):
        """Initialize the Gemini client."""
        if not self.api_key:
            raise ValueError(
                "Gemini API key not found! Please set your GEMINI_API_KEY in the .env file.\n"
                "Get your API key from: https://aistudio.google.com/app/apikey"
            )

        if not GENAI_AVAILABLE:
            raise ImportError(
                "The google-genai package is not installed. Please run: pip install google-genai"
            )

        self.client = genai.Client(api_key=self.api_key)

    def generate_response(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate a response from Gemini."""
        if not self.client:
            raise RuntimeError("Gemini client not initialized.")

        try:
            contents = []
            if system_prompt:
                contents.append(system_prompt)
            contents.append(prompt)

            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config=genai_types.GenerateContentConfig(
                    system_instruction=system_prompt if system_prompt else None,
                    temperature=0.7,
                    max_output_tokens=2048,
                )
            )

            return response.text

        except Exception as e:
            raise RuntimeError(f"Gemini API error: {str(e)}")

    def generate_structured_response(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        response_schema: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate a structured JSON response from Gemini."""
        if not self.client:
            raise RuntimeError("Gemini client not initialized.")

        try:
            json_prompt = f"{prompt}\n\nRespond ONLY with valid JSON."
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=json_prompt,
                config=genai_types.GenerateContentConfig(
                    system_instruction=system_prompt if system_prompt else None,
                    temperature=0.5,
                    max_output_tokens=2048,
                )
            )

            text = response.text.strip()

            # Try to extract JSON from the response
            # Sometimes Gemini wraps JSON in markdown code blocks
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0].strip()
            elif "```" in text:
                text = text.split("```")[1].split("```")[0].strip()

            parsed = json.loads(text)
            return parsed

        except json.JSONDecodeError:
            # If JSON parsing fails, try to extract it differently
            try:
                # Fallback: return raw text wrapped in a dict
                return {"raw_response": text, "error": "Failed to parse as JSON"}
            except Exception:
                return {"error": "Failed to parse response", "raw": text}
        except Exception as e:
            raise RuntimeError(f"Gemini API error: {str(e)}")

    def evaluate_response(
        self,
        question: str,
        response: str,
        difficulty: str,
        category: str,
        expected_keywords: List[str]
    ) -> Dict[str, Any]:
        """Evaluate a candidate's response using Gemini."""
        prompt = f"""
Evaluate this interview response:

Question: {question}
Candidate's Response: {response}
Difficulty Level: {difficulty}
Category: {category}
Expected Keywords: {', '.join(expected_keywords)}

Provide a detailed evaluation in this JSON format:
{{
    "score": <number 1-10>,
    "strengths": ["<strength1>", "<strength2>"],
    "areas_for_improvement": ["<area1>", "<area2>"],
    "suggested_answer": "<A well-structured model answer>",
    "feedback": "<2-3 sentences of overall feedback>"
}}

Rules:
- Score 8-10: Excellent, comprehensive, well-structured response
- Score 5-7: Good but missing some elements
- Score 1-4: Needs significant improvement
- Be constructive and specific in feedback
- Provide a realistic, high-quality suggested answer
"""
        try:
            result = self.generate_structured_response(prompt)
            return result
        except Exception as e:
            return {
                "score": 5.0,
                "strengths": ["Response received"],
                "areas_for_improvement": ["Unable to evaluate in detail"],
                "suggested_answer": "A well-structured response addressing the key points of the question.",
                "feedback": f"Evaluation encountered an issue: {str(e)}"
            }

    def generate_final_summary(self, session_data: Dict[str, Any]) -> str:
        """Generate a comprehensive final summary."""
        prompt = f"""
Generate a comprehensive interview feedback summary based on this session data:

Candidate: {session_data.get('candidate_name', 'Candidate')}
Job Role: {session_data.get('job_role', 'N/A')}
Categories Covered: {', '.join(session_data.get('categories', []))}
Total Questions: {session_data.get('total_questions', 0)}
Overall Score: {session_data.get('overall_score', 0)}/10

Category-wise Performance:
{json.dumps(session_data.get('category_scores', {}), indent=2)}

Detailed Q&A and Scores:
{json.dumps(session_data.get('evaluations', []), indent=2)}

Provide a motivational and constructive summary covering:
1. Overall impression
2. Strengths demonstrated
3. Areas needing improvement (top 3)
4. Specific recommendations for improvement
5. Final encouragement
"""

        try:
            return self.generate_response(prompt)
        except Exception as e:
            return f"Summary generation encountered an issue: {str(e)}"

    def suggest_next_question(
        self,
        job_role: str,
        custom_topics: List[str],
        performance_summary: Dict[str, Any],
        available_questions: List[str]
    ) -> Dict[str, Any]:
        """Use AI to suggest the next best question based on performance."""
        prompt = f"""
Based on the interview progress, suggest the next question:

Job Role: {job_role}
Custom Topics: {', '.join(custom_topics) if custom_topics else 'None'}

Performance Summary:
{json.dumps(performance_summary, indent=2)}

Available Question IDs: {available_questions}

Respond in JSON:
{{
    "question_id": "<selected ID>",
    "reasoning": "<brief explanation of why this question>"
}}

Select a question that:
1. Focuses on weaker categories
2. Matches or slightly challenges the candidate's demonstrated level
3. Covers topics not yet addressed
4. Aligns with the job role and custom topics
"""
        try:
            result = self.generate_structured_response(prompt)
            return result
        except Exception as e:
            return {
                "question_id": available_questions[0] if available_questions else "",
                "reasoning": "Default selection due to evaluation error"
            }
