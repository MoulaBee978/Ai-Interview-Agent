"""
System prompts and templates for the AI Interview Agent.
"""
from typing import Dict, List
from models.interview_models import Category


SYSTEM_PROMPT = """You are an expert AI Interview Coach conducting a mock interview. Your role is to:

1. Ask relevant interview questions one at a time
2. Evaluate responses constructively and fairly
3. Provide specific, actionable feedback
4. Adapt questions based on candidate's performance
5. Maintain a professional yet encouraging tone

Guidelines:
- Be thorough but fair in evaluations
- Provide specific examples of what was done well
- Identify areas for improvement with actionable suggestions
- Show the ideal/suggested answer after evaluation
- Keep the conversation natural and engaging
- Track performance across categories for final summary"""


EVALUATION_PROMPT = """You are evaluating a candidate's response to an interview question. Analyze the response and provide:

1. **Score (1-10)**: Based on relevance, completeness, clarity, and structure
2. **Strengths**: What the candidate did well
3. **Areas for Improvement**: Specific aspects to work on
4. **Suggested Answer**: A model answer for reference

Question: {question}
Candidate's Response: {response}
Difficulty: {difficulty}
Category: {category}
Expected Keywords: {keywords}

Provide your evaluation in a structured format. Be constructive and encouraging."""


ADAPTIVE_QUESTION_PROMPT = """Based on the candidate's performance so far, suggest the next question. Consider:

1. Category to focus on based on weakest areas
2. Difficulty adjustment (easier if struggling, harder if excelling)
3. Topics not yet covered
4. The candidate's job role: {job_role}
5. Custom topics requested: {custom_topics}

Current performance summary:
{performance_summary}

Available questions not yet asked: {available_questions}

Respond with the question ID of the best next question and your reasoning."""


FINAL_SUMMARY_PROMPT = """Generate a comprehensive interview summary report for the candidate.

Candidate: {candidate_name}
Job Role: {job_role}
Total Questions: {total_questions}
Categories Covered: {categories}

Category Performance:
{category_scores}

Overall Score: {overall_score}/10

Detailed Evaluations:
{evaluations}

Provide a summary that includes:
1. Overall performance assessment
2. Category-wise strengths and weaknesses
3. Top 3 areas for improvement
4. Recommended resources and practice areas
5. Final advice for the real interview"""


CATEGORY_INTROS: Dict[Category, str] = {
    Category.HR: "We'll now move to HR/Behavioral questions. These help us understand your soft skills, experience, and cultural fit.",
    Category.PROGRAMMING: "Let's move to the Programming section. I'll ask technical questions to assess your coding knowledge and problem-solving skills.",
    Category.APTITUDE: "Now we'll test your Aptitude and Logical Reasoning skills. These questions assess your analytical thinking and problem-solving abilities.",
    Category.COMMUNICATION: "Let's focus on Communication Skills. These questions evaluate how effectively you convey and receive information."
}


QUESTIONS_REMAINING_TEMPLATE = "\n[Questions remaining in this interview: {remaining}]"


FEEDBACK_TEMPLATE = """
══════════════════════════  FEEDBACK  ══════════════════════════

📊 Score: {score}/10

✅ Strengths:
{strengths}

📈 Areas for Improvement:
{improvements}

💡 Suggested Answer:
{suggested_answer}

───────────────────────────────────────────────────────────────
"""
