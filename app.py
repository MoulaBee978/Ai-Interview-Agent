#!/usr/bin/env python3
"""
AI Interview Preparation Agent - Web UI
Flask backend serving a browser-based mock interview experience.
"""
import os
import sys
import json
import uuid
from typing import List, Optional, Dict, Any
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session

from config import CATEGORIES, PROGRAMMING_LANGUAGES, MAX_QUESTIONS_PER_SESSION
from models.interview_models import Category, InterviewSession
from services.interview_engine import InterviewEngine

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Store active sessions (in production, use a database)
active_sessions: Dict[str, Dict[str, Any]] = {}


def get_engine_and_session(session_id: str) -> tuple:
    """Get the engine and session data for a given session_id."""
    data = active_sessions.get(session_id)
    if not data:
        return None, None
    return data.get("engine"), data.get("session")


@app.route("/")
def index():
    """Serve the main application page with pre-loaded categories and languages."""
    # Build categories data as JSON for direct embedding in HTML
    cats_data = {}
    for key, cat in CATEGORIES.items():
        cats_data[key] = {
            "name": cat["name"],
            "description": cat["description"],
            "icon": cat["icon"]
        }
    return render_template(
        "index.html",
        categories_json=json.dumps(cats_data),
        languages_json=json.dumps(PROGRAMMING_LANGUAGES)
    )


@app.route("/favicon.ico")
def favicon():
    """Return empty favicon to avoid 404 errors."""
    return "", 204


@app.route("/api/categories", methods=["GET"])
def get_categories():
    """Return available interview categories."""
    cats = {}
    for key, cat in CATEGORIES.items():
        cats[key] = {
            "name": cat["name"],
            "description": cat["description"],
            "icon": cat["icon"]
        }
    return jsonify({"categories": cats})


@app.route("/api/languages", methods=["GET"])
def get_languages():
    """Return available programming languages."""
    return jsonify({"languages": PROGRAMMING_LANGUAGES})


@app.route("/api/start-session", methods=["POST"])
def start_session():
    """Initialize a new interview session."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400

        name = data.get("name", "Candidate")
        role = data.get("role", "Software Engineer")
        selected_categories = data.get("categories", [])
        custom_topics = data.get("custom_topics", [])
        programming_languages = data.get("programming_languages", [])

        if not selected_categories:
            return jsonify({"error": "Please select at least one category"}), 400

        # Convert category strings to enum values
        cat_enums = []
        for cat_key in selected_categories:
            try:
                cat_enums.append(Category(cat_key))
            except ValueError:
                return jsonify({"error": f"Invalid category: {cat_key}"}), 400

        # Create engine and session
        engine = InterviewEngine()
        interview_session = engine.create_session(
            candidate_name=name,
            job_role=role,
            categories=cat_enums,
            custom_topics=custom_topics,
            programming_languages=programming_languages
        )

        session_id = interview_session.session_id
        active_sessions[session_id] = {
            "engine": engine,
            "session": interview_session
        }

        return jsonify({
            "session_id": session_id,
            "candidate_name": name,
            "job_role": role,
            "categories": [CATEGORIES[c.value]["name"] for c in cat_enums],
            "total_questions": min(
                MAX_QUESTIONS_PER_SESSION,
                max(len(cat_enums) * 3, 5)
            )
        })

    except Exception as e:
        return jsonify({"error": f"Failed to start session: {str(e)}"}), 500


@app.route("/api/next-question", methods=["POST"])
def next_question():
    """Get the next interview question (one at a time)."""
    try:
        data = request.get_json()
        session_id = data.get("session_id") if data else None

        if not session_id:
            return jsonify({"error": "No session ID provided"}), 400

        engine, interview_session = get_engine_and_session(session_id)
        if not engine or not interview_session:
            return jsonify({"error": "Session not found"}), 404

        if not engine.should_continue():
            return jsonify({"status": "complete", "message": "Interview complete!"})

        question = engine.get_next_question()
        if not question:
            return jsonify({"status": "complete", "message": "No more questions available"})

        current_q_num = len(interview_session.questions_asked)
        total_questions = min(
            MAX_QUESTIONS_PER_SESSION,
            max(len(interview_session.selected_categories) * 3, 5)
        )

        return jsonify({
            "status": "question",
            "question": {
                "id": question.question_id,
                "text": question.question_text,
                "category": question.category.value,
                "category_name": CATEGORIES.get(question.category.value, {}).get("name", question.category.value),
                "difficulty": question.difficulty.value,
                "hint": question.hint,
                "topic": question.topic,
                "language": question.language
            },
            "progress": {
                "current": current_q_num,
                "total": total_questions
            }
        })

    except Exception as e:
        return jsonify({"error": f"Failed to get next question: {str(e)}"}), 500


@app.route("/api/submit-answer", methods=["POST"])
def submit_answer():
    """Submit an answer and get evaluation (one at a time)."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400

        session_id = data.get("session_id")
        answer = data.get("answer", "").strip()

        if not session_id:
            return jsonify({"error": "No session ID provided"}), 400
        if not answer:
            return jsonify({"error": "Please provide an answer"}), 400

        engine, interview_session = get_engine_and_session(session_id)
        if not engine or not interview_session:
            return jsonify({"error": "Session not found"}), 404

        # Process and evaluate
        evaluation = engine.process_response(answer)

        # Build feedback response
        score_color = "excellent" if evaluation.score >= 8 else "good" if evaluation.score >= 6 else "needs-work"

        return jsonify({
            "evaluation": {
                "score": round(evaluation.score, 1),
                "score_color": score_color,
                "feedback": evaluation.feedback,
                "strengths": evaluation.strengths,
                "improvements": evaluation.areas_for_improvement,
                "suggested_answer": evaluation.suggested_answer
            },
            "progress": {
                "questions_answered": len(interview_session.evaluations),
                "total_questions": min(
                    MAX_QUESTIONS_PER_SESSION,
                    max(len(interview_session.selected_categories) * 3, 5)
                ),
                "category_scores": {
                    cat: round(score, 1)
                    for cat, score in interview_session.category_scores.items()
                },
                "overall_score": round(interview_session.total_score, 1)
            }
        })

    except Exception as e:
        return jsonify({"error": f"Failed to evaluate answer: {str(e)}"}), 500


@app.route("/api/session-summary", methods=["POST"])
def session_summary():
    """Get the final interview summary."""
    try:
        data = request.get_json()
        session_id = data.get("session_id") if data else None

        if not session_id:
            return jsonify({"error": "No session ID provided"}), 400

        engine, interview_session = get_engine_and_session(session_id)
        if not engine or not interview_session:
            return jsonify({"error": "Session not found"}), 404

        summary = interview_session.generate_summary()

        # Generate AI feedback summary
        try:
            from services.gemini_service import GeminiService
            gemini = GeminiService()
            ai_feedback = gemini.generate_final_summary(summary)
            summary["ai_feedback"] = ai_feedback
        except Exception:
            summary["ai_feedback"] = "Great effort! Keep practicing to improve your interview skills."

        return jsonify({
            "summary": summary
        })

    except Exception as e:
        return jsonify({"error": f"Failed to get summary: {str(e)}"}), 500


@app.route("/api/end-session", methods=["POST"])
def end_session():
    """End the session and clean up."""
    try:
        data = request.get_json()
        session_id = data.get("session_id") if data else None

        if session_id and session_id in active_sessions:
            engine, interview_session = get_engine_and_session(session_id)
            if engine:
                engine.end_session()
            del active_sessions[session_id]

        return jsonify({"status": "ended"})

    except Exception as e:
        return jsonify({"error": f"Failed to end session: {str(e)}"}), 500


if __name__ == "__main__":
    # Check for API key
    from config import GEMINI_API_KEY
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        print("=" * 60)
        print("  ERROR: Gemini API key not configured!")
        print("=" * 60)
        print("\nTo set up your API key:")
        print("  1. Open the .env file in the project root")
        print("  2. Replace 'your_gemini_api_key_here' with your actual Gemini API key")
        print("  3. Get your free API key from: https://aistudio.google.com/app/apikey\n")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("  🎯 AI Interview Preparation Agent")
    print("  🌐 Web UI starting on http://127.0.0.1:5000")
    print("=" * 60 + "\n")
    app.run(debug=True, host="127.0.0.1", port=5000)

