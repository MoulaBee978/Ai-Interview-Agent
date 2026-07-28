# 🎯 AI Interview Preparation Agent

Your personal AI-powered mock interview coach. Practice with real interview questions across multiple categories, get instant AI-driven feedback, and track your progress — all through a modern web interface.

---

## 📋 Table of Contents

- [Features](#-features)
- [Quick Start](#-quick-start)
- [Project Architecture](#-project-architecture)
- [Detailed Workflow](#-detailed-workflow)
- [API Endpoints](#-api-endpoints)
- [Project Structure](#-project-structure)
- [How the Code Flows](#-how-the-code-flows)
- [CLI Version](#-cli-version-alternative)
- [Troubleshooting](#-troubleshooting)
- [Tech Stack](#-tech-stack)

---

## ✨ Features

- **🤖 AI-Powered Interviews** — Uses Google Gemini AI to ask questions, evaluate responses, and provide detailed feedback
- **📚 Multiple Categories** — HR/Behavioral, Programming (15+ languages), Aptitude/Logical Reasoning, Communication Skills
- **🔄 Adaptive Learning** — AI selects questions based on your performance, focusing on weaker areas
- **⚡ One Question at a Time** — Natural interview flow: see a question, answer it, get feedback, move to the next
- **📊 Detailed Insights** — Per-category scoring, strengths/improvements analysis, and suggested model answers
- **🎨 Modern Web UI** — Beautiful, responsive interface built with HTML, CSS, and JavaScript (no complex frameworks)
- **🔍 RAG-Powered Retrieval** — ChromaDB vector database for intelligent question selection based on context
- **🎮 CLI & Web** — Both terminal-based and browser-based interfaces available

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.9 or higher
- A Google Gemini API key (free) — [Get one here](https://aistudio.google.com/app/apikey)

### 2. Setup

```bash
# Clone the repository
git clone <repository-url>
cd ai_interview_prep_agent

# Create a virtual environment (recommended)
python -m venv venv

# Activate it:
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root with your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your actual Gemini API key.

> **Note:** The ChromaDB cache (for RAG question retrieval) will be automatically created in the `chroma_db/` directory on first run. This is excluded from git via `.gitignore`.

### 4. Run the Web UI

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

### 5. Start Practicing!

1. Click **"Start Your Practice"**
2. Enter your name, job role, and any custom topics
3. Select interview categories (HR, Programming, Aptitude, Communication)
4. If you select Programming, choose your languages
5. Click **"Begin Interview"**
6. Answer questions one at a time and get instant AI feedback
7. View your comprehensive summary at the end

---

## 🏗 Project Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                        │
│  ┌─────────────────────┐    ┌─────────────────────────┐ │
│  │   Web UI (Flask)    │    │   CLI (Rich Terminal)   │ │
│  │   templates/index   │    │   main.py               │ │
│  │   static/js, css    │    │                         │ │
│  └────────┬────────────┘    └───────────┬─────────────┘ │
└───────────┼──────────────────────────────┼──────────────┘
            │                              │
            ▼                              ▼
┌─────────────────────────────────────────────────────────┐
│                    CORE ENGINE                           │
│  ┌──────────────────────────────────────────────────┐   │
│  │            InterviewEngine                        │   │
│  │  • Session Management                            │   │
│  │  • Question Selection (Adaptive)                 │   │
│  │  • Response Processing                           │   │
│  │  • Progress Tracking                             │   │
│  └───────┬──────────────┬──────────────┬────────────┘   │
│          │              │              │                 │
│          ▼              ▼              ▼                 │
│  ┌──────────┐  ┌──────────────┐  ┌───────────────┐     │
│  │ Gemini   │  │ Evaluation   │  │ RAG Service   │     │
│  │ Service  │  │ Service      │  │ (ChromaDB)    │     │
│  │ (AI)     │  │ (Scoring)    │  │ (Vector       │     │
│  │          │  │              │  │  Search)      │     │
│  └──────────┘  └──────────────┘  └───────────────┘     │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│                    DATA LAYER                            │
│  ┌──────────────────┐  ┌────────────────────────────┐   │
│  │  Question Bank   │  │  Data Models               │   │
│  │  (200+ Questions) │  │  InterviewSession          │   │
│  │  seed_data.py    │  │  InterviewQuestion          │   │
│  │                  │  │  EvaluationResult           │   │
│  └──────────────────┘  └────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Component Breakdown

| Component | File | Responsibility |
|-----------|------|---------------|
| **Flask Web Server** | `app.py` | HTTP API endpoints, session management, template rendering |
| **Core Engine** | `services/interview_engine.py` | Orchestrates the interview flow, adaptive question selection |
| **AI Service** | `services/gemini_service.py` | Google Gemini API integration for question asking, evaluation, feedback |
| **Evaluation Service** | `services/evaluation_service.py` | Scores responses, generates structured feedback |
| **RAG Service** | `services/rag_service.py` | ChromaDB vector search for intelligent question retrieval |
| **Frontend JS** | `static/js/app.js` | Single-page application logic, state management, API calls |
| **Frontend CSS** | `static/css/style.css` | All styling (dark theme, animations, responsive) |
| **Frontend HTML** | `templates/index.html` | Main page structure with all screens |
| **Data Models** | `models/interview_models.py` | Pydantic models for questions, sessions, evaluations |
| **Question Bank** | `question_bank/seed_data.py` | 200+ hardcoded interview questions |
| **Configuration** | `config.py` | API keys, categories, language lists, settings |

---

## 🔄 Detailed Workflow

### Complete User Journey (Web UI)

```
WELCOME SCREEN          SETUP SCREEN           INTERVIEW SCREEN         SUMMARY SCREEN
   ┌──────┐              ┌──────┐               ┌──────┐                ┌──────┐
   │      │──[Click]──►  │      │──[Click]──►   │      │──[Auto]──►     │      │
   │ Start│  "Start Your │ Fill │  "Begin       │ Q&A  │   All Qs       │ Final│
   │      │  Practice"   │ Form │  Interview"   │ Loop │   Answered     │Report│
   └──────┘              └──────┘               └──────┘                └──────┘
                         Fields:                1. Question appears
                          - Name                2. Type answer in 
                          - Role                    text box
                          - Topics              3. Press Enter / Send
                          - Categories          4. AI evaluates
                          - Languages           5. Score + Feedback
                                                6. Click "Next Question"
                                                7. Repeat until done
```

### Step-by-Step Code Flow

#### Phase 1: Session Setup

```
User fills form → startInterview() in app.js
                           │
                           ▼
              POST /api/start-session (Flask)
                           │
                           ▼
              app.py :: start_session()
                ├── Validate input fields
                ├── Convert category strings → Category enum
                ├── Create InterviewEngine instance
                ├── engine.create_session(name, role, categories, ...)
                │     └── InterviewSession(
                │           session_id = uuid,
                │           candidate_name,
                │           job_role,
                │           selected_categories,
                │           ...
                │         )
                └── Return session_id, total_questions
                           │
                           ▼
              Frontend: showScreen('interview-screen')
                        addWelcomeMessage()
                        setTimeout → getNextQuestion()
```

#### Phase 2: Main Q&A Loop

```
getNextQuestion()
      │
      ▼
POST /api/next-question
      │
      ▼
app.py :: next_question()
  ├── engine.should_continue()? 
  │     ├── Check MAX_QUESTIONS_PER_SESSION (15)
  │     └── Check score thresholds
  │
  ├── engine.get_next_question()
  │     ├── Get all questions from seed_data.py
  │     ├── Filter by selected categories & languages
  │     ├── Remove already-asked questions
  │     ├── Adaptive selection:
  │     │     ├── Gemini AI suggests based on performance
  │     │     ├── RAG (ChromaDB) retrieves similar questions
  │     │     └── Fallback: weakest category focus
  │     └── Return InterviewQuestion object
  │
  └── Return question data to frontend
            │
            ▼
displayQuestion() → enableInput()
            │
            ▼
User types answer → Press Enter / Click Send
            │
            ▼
submitAnswer()
      │
      ▼
POST /api/submit-answer
      │
      ▼
app.py :: submit_answer()
  ├── engine.process_response(answer)
  │     ├── Create UserResponse object
  │     ├── evaluation_service.evaluate_response(question, response)
  │     │     ├── Call Gemini AI to score (1-10)
  │     │     ├── Extract strengths
  │     │     ├── Extract areas for improvement
  │     │     ├── Generate suggested answer
  │     │     └── Return EvaluationResult
  │     └── Store evaluation in session
  │
  └── Return evaluation + progress data
            │
            ▼
displayEvaluation()
  ├── Show score with color coding
  ├── List strengths
  ├── List improvements
  ├── Show model answer
  └── Show category progress bars
            │
            ▼
If more questions → showContinueButton()
If complete → showCompletionMessage() → showSummary()
```

#### Phase 3: Summary Generation

```
showSummary()
      │
      ▼
POST /api/session-summary
      │
      ▼
app.py :: session_summary()
  ├── interview_session.generate_summary()
  │     ├── Calculate overall_score (average)
  │     ├── Calculate per-category scores
  │     ├── Compile all evaluations
  │     └── Return summary dict
  │
  ├── gemini_service.generate_final_summary(summary)
  │     └── AI generates personalized feedback text
  │
  └── Return complete summary
            │
            ▼
renderSummary()
  ├── Show overall score (0-10)
  ├── Show per-category score bars
  └── Show AI coach feedback text
            │
            ▼
POST /api/end-session → cleanup
```

### Adaptive Question Selection Logic

```
get_next_question()
      │
      ├── 1. Collect ALL questions from seed_data
      │
      ├── 2. FILTER by:
      │     ├── Selected categories (HR, PROGRAMMING, etc.)
      │     └── Programming languages (if applicable)
      │
      ├── 3. REMOVE already asked questions
      │
      ├── 4. TRY: Gemini AI suggestion
      │     └── Send performance summary → get question_id
      │
      ├── 5. TRY: RAG service (ChromaDB)
      │     └── Vector similarity search on job role + topics
      │
      ├── 6. FALLBACK: Focus on weakest category
      │     └── (Category with lowest average score)
      │
      └── 7. ULTIMATE FALLBACK: Random selection
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|-------------|----------|
| `GET` | `/` | Serve main page | — | HTML page |
| `GET` | `/api/categories` | Get available categories | — | `{categories: {...}}` |
| `GET` | `/api/languages` | Get programming languages | — | `{languages: [...]}` |
| `POST` | `/api/start-session` | Start new interview session | `{name, role, categories, custom_topics, programming_languages}` | `{session_id, categories, total_questions}` |
| `POST` | `/api/next-question` | Get next question | `{session_id}` | `{question {...}, progress {...}}` |
| `POST` | `/api/submit-answer` | Submit answer for evaluation | `{session_id, answer}` | `{evaluation {...}, progress {...}}` |
| `POST` | `/api/session-summary` | Get final summary | `{session_id}` | `{summary {...}}` |
| `POST` | `/api/end-session` | End and cleanup session | `{session_id}` | `{status: "ended"}` |

### Response Details

**`/api/start-session` Response:**
```json
{
  "session_id": "a1b2c3d4",
  "candidate_name": "John Doe",
  "job_role": "Software Engineer",
  "categories": ["HR Interview", "Programming Interview"],
  "total_questions": 10
}
```

**`/api/next-question` Response:**
```json
{
  "status": "question",
  "question": {
    "id": "hr_001",
    "text": "Tell me about a time you had a conflict at work...",
    "category": "HR",
    "category_name": "HR Interview",
    "difficulty": "MEDIUM",
    "hint": "Focus on the STAR method...",
    "topic": "conflict resolution",
    "language": null
  },
  "progress": {
    "current": 2,
    "total": 10
  }
}
```

**`/api/submit-answer` Response:**
```json
{
  "evaluation": {
    "score": 7.5,
    "score_color": "good",
    "feedback": "Good response! You clearly outlined the situation...",
    "strengths": ["Clear structure", "Specific example"],
    "improvements": ["Could mention outcome more explicitly"],
    "suggested_answer": "A strong answer would be..."
  },
  "progress": {
    "questions_answered": 2,
    "total_questions": 10,
    "category_scores": {"HR": 7.5, "Programming": 8.0},
    "overall_score": 7.7
  }
}
```

---

## 📂 Project Structure

```
ai_interview_prep_agent/
│
├── app.py                          # 🔵 FLASK WEB SERVER (main entry for web)
│                                      Route handlers, session management,
│                                      JSON API endpoints
│
├── main.py                         # 🟢 CLI APPLICATION (alternative entry)
│                                      Terminal-based interview flow
│
├── config.py                       # ⚙️ CONFIGURATION
│                                      API keys, categories, language lists,
│                                      constants (MAX_QUESTIONS, thresholds)
│
├── requirements.txt                # 📦 PYTHON DEPENDENCIES
│
├── .env                            # 🔑 API KEY (not tracked in git)
│
├── .gitignore
│
├── README.md                       # 📖 THIS FILE
│
├── chroma_db/                      # 🗄️ VECTOR DATABASE (auto-created)
│
├── models/
│   └── interview_models.py         # 🧩 DATA MODELS
│                                      - Category (enum)
│                                      - DifficultyLevel (enum)
│                                      - InterviewQuestion
│                                      - InterviewSession
│                                      - UserResponse
│                                      - EvaluationResult
│
├── question_bank/
│   └── seed_data.py                # 📚 200+ INTERVIEW QUESTIONS
│                                      Organized by category with:
│                                      - question_id, text, difficulty
│                                      - hint, topic, language
│
├── services/
│   ├── interview_engine.py         # 🎯 CORE ENGINE
│   │                                  Session lifecycle, question selection,
│   │                                  response processing, adaptive logic
│   │
│   ├── gemini_service.py           # 🤖 AI SERVICE
│   │                                  Google Gemini API calls:
│   │                                  - generate_question()
│   │                                  - evaluate_response()
│   │                                  - suggest_next_question()
│   │                                  - generate_final_summary()
│   │
│   ├── evaluation_service.py       # 📊 EVALUATION SERVICE
│   │                                  Structures AI feedback into:
│   │                                  - score calculation
│   │                                  - strengths extraction
│   │                                  - improvements extraction
│   │                                  - session summary generation
│   │
│   └── rag_service.py              # 🔍 RAG SERVICE
│                                     ChromaDB vector store:
│                                     - question embeddings generation
│                                     - similarity search
│                                     - context-aware retrieval
│
├── utils/
│   ├── display.py                  # 🖥️ CLI DISPLAY (Rich library)
│   ├── prompts.py                  # 📝 AI SYSTEM PROMPTS
│
├── templates/
│   └── index.html                  # 🖼️ WEB UI TEMPLATE
│                                      - Welcome screen
│                                      - Setup form with categories
│                                      - Interview chat interface
│                                      - Summary/report screen
│
└── static/
    ├── css/
    │   └── style.css               # 🎨 WEB UI STYLES
    │                                  Dark theme, animations,
    │                                  responsive design, custom components
    │
    └── js/
        └── app.js                  # ⚡ FRONTEND LOGIC
                                       State management, API calls,
                                       DOM manipulation, animations,
                                       keyboard shortcuts
```

---

## 🔬 How the Code Flows

### Frontend (app.js) → Backend (app.py) → Services

```
User Action                app.js Function             Flask Endpoint              Service Layer
───────────                ────────────────            ──────────────              ─────────────
                                                                                   
Page Load                  DOMContentLoaded            GET /                       
                           (renders grids)             (index.html)                
                                                                                   
Click "Start"              showSetup()                 
                                                                                   
Click "Begin Interview"    startInterview() ──────────► POST /api/start-session ──► InterviewEngine
                           │                            │                          .create_session()
                           │                            └── InterviewSession ◄────┘
                           │                          
                           showScreen('interview')
                           addWelcomeMessage()
                           getNextQuestion() ─────────► POST /api/next-question ──► InterviewEngine
                                                         │                          .get_next_question()
                                                         │                            ├── Gemini AI suggest
                                                         │                            ├── RAG search
                                                         │                            └── Fallback logic
                                                         └── Question ◄─────────────┘

User types answer          submitAnswer() ─────────────► POST /api/submit-answer ──► InterviewEngine
                           │                              │                          .process_response()
                           │                              │                            └── EvaluationService
                           │                              │                                  .evaluate_response()
                           │                              │                                    └── GeminiService
                           │                              └── Evaluation ◄─────────┘          .evaluate()
                           │
                           displayEvaluation()
                           showContinueButton() / showSummary()
                                                                                   
Click "View Results"       showSummary() ─────────────► POST /api/session-summary ─► InterviewSession
                                                                                     .generate_summary()
                                                                                     └── GeminiService
                                                                                          .generate_final_summary()
                           renderSummary()
                                                                                   
Auto cleanup               (finally block) ───────────► POST /api/end-session ────► InterviewEngine
                                                                                     .end_session()
```

### Frontend State Management

```javascript
const state = {
    sessionId: null,          // Active interview session UUID
    categories: {},           // Category definitions from server
    languages: [],            // Available programming languages
    selectedCategories: [],   // User's category selection
    selectedLanguages: [],    // User's language selection
    currentQuestion: null,    // Currently displayed question
    isProcessing: false,      // Prevent double-submission
    isComplete: false,        // Interview finished flag
    questionCount: 0,         // Current question number
    totalQuestions: 0,        // Total questions in session
    overallScore: 0,          // Running average score
    categoryScores: {}        // Per-category score tracking
};
```

### Input Area Visibility (Critical Fix)

The **input area** where users type their answers was originally hidden because its container (`#input-area`) had `style="display: none"` in the HTML and was **never shown** by the JavaScript. The fix ensures:

```
enableInput() → Sets #input-area.style.display = 'block'  ← THE FIX
             → Enables textarea and send button
             → Focuses the textarea

disableInput() → Disables textarea and send button
               → Does NOT hide the container (input remains visible)

hideInput() → Sets #input-area.style.display = 'none'    ← NEW FUNCTION
            → Called during showCompletionMessage()
```

---

## 🖥️ CLI Version (Alternative)

If you prefer the command line, you can also use the original CLI interface:

```bash
python main.py
```

The CLI version uses the same backend services (`InterviewEngine`, `GeminiService`, etc.) but with a terminal-based UI powered by the Rich library.

### CLI Flow:
1. Enter your name and job role
2. Select categories by number (e.g., `1,3` or `all`)
3. Select programming languages (if applicable)
4. Confirm setup
5. Answer questions one-by-one in the terminal
6. View feedback and final summary
7. Optionally save report to JSON file

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| **"Gemini API key not configured"** | Create `.env` file with `GEMINI_API_KEY=your_key`. Get free key from https://aistudio.google.com/app/apikey |
| **ChromaDB errors on first run** | Normal — ChromaDB downloads model files on first use. The Gemini embedding function is used to avoid large ONNX downloads. |
| **Port 5000 is already in use** | Change port in `app.py`: `app.run(port=5001)` |
| **"google-genai package not installed"** | Run `pip install -r requirements.txt` |
| **No questions appear in the interview** | Ensure you have selected at least one category and that the `question_bank/seed_data.py` contains questions for that category |
| **Blank page when opening app** | Check browser console (F12) for JS errors. Ensure Flask server is running. |
| **API calls returning 500 errors** | Check terminal running Flask for detailed error traceback. Ensure Gemini API key is valid and has quota. |

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Backend language |
| **Flask** | Web framework (lightweight, no ORM) |
| **Google Gemini API** | AI for question generation, evaluation, feedback |
| **ChromaDB** | Vector database for RAG-based question retrieval |
| **HTML5 / CSS3** | Frontend structure and styling |
| **Vanilla JavaScript** | Frontend logic (no frameworks) |
| **Rich Library** | CLI terminal UI (colors, tables, formatting) |
| **Pydantic** | Data validation and models |
| **python-dotenv** | Environment variable management |

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

MIT License — feel free to use, modify, and share!

---

*Built with ❤️ to help you ace your next interview.*

