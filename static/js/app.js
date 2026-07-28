/* ============================================
   AI Interview Preparation Agent - Frontend Logic
   ============================================ */

// ===== State Management =====
const state = {
    sessionId: null,
    categories: {},
    languages: [],
    selectedCategories: [],
    selectedLanguages: [],
    currentQuestion: null,
    isProcessing: false,
    isComplete: false,
    questionCount: 0,
    totalQuestions: 0,
    overallScore: 0,
    categoryScores: {}
};

// ===== Initialization =====
document.addEventListener('DOMContentLoaded', function() {
    // Read pre-loaded data from JSON script tags (embedded by Flask - no JS linter errors)
    var catScript = document.getElementById('initial-categories');
    var langScript = document.getElementById('initial-languages');
    try {
        if (catScript && catScript.textContent) {
            state.categories = JSON.parse(catScript.textContent);
        }
    } catch(e) { console.error('Categories parse error:', e); }
    try {
        if (langScript && langScript.textContent) {
            state.languages = JSON.parse(langScript.textContent);
        }
    } catch(e) { console.error('Languages parse error:', e); }
    // Render grids immediately
    renderCategoryGrid();
    renderLanguageGrid();
});

// ===== Screen Navigation =====
function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(function(s) { s.style.display = 'none'; });
    var screen = document.getElementById(screenId);
    if (screen) screen.style.display = 'flex';
}

function showSetup() {
    showScreen('setup-screen');
}

// ===== Category Grid =====
function renderCategoryGrid() {
    var grid = document.getElementById('category-grid');
    grid.innerHTML = '';
    Object.keys(state.categories).forEach(function(key) {
        var cat = state.categories[key];
        var card = document.createElement('div');
        card.className = 'category-card';
        card.dataset.key = key;
        card.innerHTML = '<span class="category-icon">' + cat.icon + '</span>' +
            '<div class="category-info">' +
                '<div class="category-name">' + cat.name + '</div>' +
                '<div class="category-desc">' + cat.description + '</div>' +
            '</div>' +
            '<div class="category-check">&#10003;</div>';
        card.addEventListener('click', function() { toggleCategory(key, card); });
        grid.appendChild(card);
    });
}

function toggleCategory(key, card) {
    card.classList.toggle('selected');
    var idx = state.selectedCategories.indexOf(key);
    if (idx > -1) {
        state.selectedCategories.splice(idx, 1);
    } else {
        state.selectedCategories.push(key);
    }
    var langSection = document.getElementById('language-section');
    if (state.selectedCategories.includes('PROGRAMMING')) {
        langSection.style.display = 'block';
    } else {
        langSection.style.display = 'none';
        state.selectedLanguages = [];
        document.querySelectorAll('.language-chip').forEach(function(c) { c.classList.remove('selected'); });
    }
}

// ===== Language Grid =====
function renderLanguageGrid() {
    var grid = document.getElementById('language-grid');
    grid.innerHTML = '';
    state.languages.forEach(function(lang) {
        var chip = document.createElement('div');
        chip.className = 'language-chip';
        chip.innerHTML = '<span class="check">&#10003;</span><span>' + lang + '</span>';
        chip.addEventListener('click', function() { toggleLanguage(lang, chip); });
        grid.appendChild(chip);
    });
}

function toggleLanguage(lang, chip) {
    chip.classList.toggle('selected');
    var idx = state.selectedLanguages.indexOf(lang);
    if (idx > -1) {
        state.selectedLanguages.splice(idx, 1);
    } else {
        state.selectedLanguages.push(lang);
    }
}

// ===== Start Interview =====
async function startInterview() {
    if (state.selectedCategories.length === 0) {
        alert('Please select at least one category.');
        return;
    }

    var name = document.getElementById('candidate-name').value.trim() || 'Candidate';
    var role = document.getElementById('job-role').value.trim() || 'Software Engineer';
    var topicsStr = document.getElementById('custom-topics').value.trim();
    var customTopics = topicsStr ? topicsStr.split(',').map(function(t) { return t.trim(); }).filter(Boolean) : [];

    try {
        var res = await fetch('/api/start-session', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                name: name,
                role: role,
                categories: state.selectedCategories,
                custom_topics: customTopics,
                programming_languages: state.selectedLanguages
            })
        });

        var data = await res.json();
        if (data.error) {
            alert(data.error);
            return;
        }

        state.sessionId = data.session_id;
        state.totalQuestions = data.total_questions;
        state.questionCount = 0;
        state.isComplete = false;

        showScreen('interview-screen');
        document.getElementById('interview-screen').classList.add('active');
        updateProgress(0);
        addWelcomeMessage(name, role, data.categories);

        setTimeout(function() { getNextQuestion(); }, 800);

    } catch (err) {
        console.error('Failed to start session:', err);
        alert('Failed to start session. Please check your connection and try again.');
    }
}

// ===== Welcome Message =====
function addWelcomeMessage(name, role, categories) {
    var chat = document.getElementById('chat-area');
    chat.innerHTML = '';

    var welcomeDiv = document.createElement('div');
    welcomeDiv.className = 'chat-message';
    welcomeDiv.innerHTML = '<div class="chat-avatar ai">&#x1F3AF;</div>' +
        '<div class="chat-bubble">' +
            '<div class="bubble-header">' +
                '<span class="bubble-name">AI Interview Coach</span>' +
                '<span class="bubble-meta">Just now</span>' +
            '</div>' +
            '<div class="bubble-content">' +
                '<div style="font-size:16px; font-weight:500; margin-bottom:8px;">Welcome, <strong>' + escapeHtml(name) + '</strong>! &#x1F44B;</div>' +
                '<div style="color:var(--text-secondary); line-height:1.7;">' +
                    'I\'ll be conducting your mock interview for the <strong>' + escapeHtml(role) + '</strong> position.<br>' +
                    '<strong>Categories:</strong> ' + categories.join(', ') + '<br>' +
                    'I\'ll ask you one question at a time. Take your time to think and respond naturally. When you\'re ready, I\'ll show the first question.' +
                '</div>' +
            '</div>' +
        '</div>';
    chat.appendChild(welcomeDiv);
    scrollToBottom();
}

// ===== Get Next Question =====
async function getNextQuestion() {
    if (state.isComplete) return;

    showTypingIndicator('Preparing your next question...');

    try {
        var res = await fetch('/api/next-question', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: state.sessionId })
        });

        var data = await res.json();
        removeTypingIndicator();

        if (data.status === 'complete') {
            showCompletionMessage(data.message || 'Interview complete!');
            return;
        }

        if (data.error) {
            showErrorMessage(data.error);
            return;
        }

        state.currentQuestion = data.question;
        state.questionCount = data.progress.current;
        state.totalQuestions = data.progress.total;

        updateProgress(state.questionCount);
        displayQuestion(data.question);

    } catch (err) {
        removeTypingIndicator();
        console.error('Failed to get question:', err);
        showErrorMessage('Failed to get question. Please try again.');
    }
}

// ===== Display Question =====
function displayQuestion(question) {
    var chat = document.getElementById('chat-area');

    var msgDiv = document.createElement('div');
    msgDiv.className = 'chat-message';

    var difficultyEmoji = question.difficulty === 'EASY' ? '&#x1F7E2;' : question.difficulty === 'MEDIUM' ? '&#x1F7E1;' : '&#x1F534;';
    var hintHtml = question.hint ? '<div class="question-hint"><strong>&#x1F4A1; Hint:</strong> ' + escapeHtml(question.hint) + '</div>' : '';

    var catIcon = state.categories[question.category] ? state.categories[question.category].icon : '&#x1F4C2;';

    msgDiv.innerHTML = '<div class="chat-avatar ai">&#x1F3AF;</div>' +
        '<div class="chat-bubble">' +
            '<div class="bubble-header">' +
                '<span class="bubble-name">AI Interview Coach</span>' +
                '<span class="bubble-meta">Question ' + state.questionCount + ' of ' + state.totalQuestions + '</span>' +
            '</div>' +
            '<div class="bubble-content">' +
                '<div class="question-category-badge">' +
                    '<span>' + catIcon + '</span>' +
                    '<span>' + escapeHtml(question.category_name || question.category) + '</span>' +
                    '<span style="margin:0 4px;">&#8226;</span>' +
                    '<span>' + difficultyEmoji + ' ' + question.difficulty + '</span>' +
                    (question.language ? '<span style="margin:0 4px;">&#8226;</span><span>&#x1F4BB; ' + escapeHtml(question.language) + '</span>' : '') +
                '</div>' +
                '<div class="question-text">' + escapeHtml(question.text) + '</div>' +
                hintHtml +
            '</div>' +
        '</div>';
    chat.appendChild(msgDiv);
    scrollToBottom();

    enableInput();
}

// ===== Submit Answer =====
async function submitAnswer() {
    if (state.isProcessing) return;

    var input = document.getElementById('answer-input');
    var answer = input.value.trim();
    if (!answer) return;

    state.isProcessing = true;
    disableInput();

    var chat = document.getElementById('chat-area');
    var userDiv = document.createElement('div');
    userDiv.className = 'chat-message user';
    userDiv.innerHTML = '<div class="chat-avatar user">&#x1F464;</div>' +
        '<div class="chat-bubble user">' +
            '<div class="bubble-header">' +
                '<span class="bubble-name">You</span>' +
                '<span class="bubble-meta">Just now</span>' +
            '</div>' +
            '<div class="bubble-content">' + escapeHtml(answer) + '</div>' +
        '</div>';
    chat.appendChild(userDiv);
    scrollToBottom();

    input.value = '';

    showTypingIndicator('Evaluating your response...');

    try {
        var res = await fetch('/api/submit-answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: state.sessionId,
                answer: answer
            })
        });

        var data = await res.json();
        removeTypingIndicator();

        if (data.error) {
            showErrorMessage(data.error);
            state.isProcessing = false;
            enableInput();
            return;
        }

        displayEvaluation(data.evaluation, data.progress);

        state.overallScore = data.progress.overall_score;
        state.categoryScores = data.progress.category_scores;

        if (data.progress.questions_answered >= state.totalQuestions) {
            state.isComplete = true;
            setTimeout(function() { showSummary(); }, 1500);
        } else {
            showContinueButton();
        }

    } catch (err) {
        removeTypingIndicator();
        console.error('Failed to submit answer:', err);
        showErrorMessage('Failed to evaluate answer. Please try again.');
        state.isProcessing = false;
        enableInput();
    }
}

// ===== Display Evaluation =====
function displayEvaluation(evaluation, progress) {
    var chat = document.getElementById('chat-area');

    var strengthsHtml = '';
    if (evaluation.strengths && evaluation.strengths.length) {
        strengthsHtml = '<div class="eval-section"><div class="eval-section-title">&#x2705; Strengths</div><ul class="eval-list">';
        evaluation.strengths.forEach(function(s) {
            strengthsHtml += '<li class="strength">' + escapeHtml(s) + '</li>';
        });
        strengthsHtml += '</ul></div>';
    }

    var improvementsHtml = '';
    if (evaluation.improvements && evaluation.improvements.length) {
        improvementsHtml = '<div class="eval-section"><div class="eval-section-title">&#x1F4C8; Areas for Improvement</div><ul class="eval-list">';
        evaluation.improvements.forEach(function(i) {
            improvementsHtml += '<li class="improvement">' + escapeHtml(i) + '</li>';
        });
        improvementsHtml += '</ul></div>';
    }

    var feedbackHtml = evaluation.feedback
        ? '<div class="eval-section"><div class="eval-section-title">&#x1F4DD; Feedback</div><div class="eval-feedback">' + escapeHtml(evaluation.feedback) + '</div>'
        : '';

    var suggestedHtml = evaluation.suggested_answer
        ? '<div class="eval-suggested"><div class="eval-suggested-title">&#x1F4A1; Model Answer</div><div class="eval-suggested-text">' + escapeHtml(evaluation.suggested_answer) + '</div>'
        : '';

    var catScoresHtml = '';
    if (progress.category_scores && Object.keys(progress.category_scores).length > 0) {
        catScoresHtml = '<div class="eval-section"><div class="eval-section-title">&#x1F4CA; Progress by Category</div><div style="display:flex; flex-direction:column; gap:8px;">';
        Object.keys(progress.category_scores).forEach(function(cat) {
            var score = progress.category_scores[cat];
            var pct = (score / 10) * 100;
            var color = score >= 8 ? 'var(--excellent)' : score >= 6 ? 'var(--good)' : 'var(--needs-work)';
            catScoresHtml += '<div style="display:flex; align-items:center; gap:10px;">' +
                '<span style="width:100px; font-size:13px; color:var(--text-secondary); flex-shrink:0;">' + escapeHtml(cat) + '</span>' +
                '<div style="flex:1; height:6px; background:var(--bg-input); border-radius:6px; overflow:hidden;">' +
                    '<div style="height:100%; width:' + pct + '%; background:' + color + '; border-radius:6px; transition:width 0.8s ease;"></div>' +
                '</div>' +
                '<span style="width:40px; text-align:right; font-size:13px; font-weight:600; color:' + color + ';">' + score + '</span>' +
            '</div>';
        });
        catScoresHtml += '</div>';
    }

    var evalDiv = document.createElement('div');
    evalDiv.className = 'chat-message';
    evalDiv.innerHTML = '<div class="chat-avatar ai">&#x1F916;</div>' +
        '<div class="chat-bubble">' +
            '<div class="bubble-header">' +
                '<span class="bubble-name">AI Coach &#xB7; Evaluation</span>' +
                '<span class="bubble-meta">Just now</span>' +
            '</div>' +
            '<div class="bubble-content" style="padding:0;">' +
                '<div class="evaluation-card">' +
                    '<div class="eval-header">' +
                        '<div class="eval-header-left">' +
                            '<span class="eval-icon">&#x1F4CA;</span>' +
                            '<span class="eval-title">Response Score</span>' +
                        '</div>' +
                        '<span class="eval-score ' + evaluation.score_color + '">' + evaluation.score + '/10</span>' +
                    '</div>' +
                    '<div class="eval-body">' +
                        feedbackHtml + strengthsHtml + improvementsHtml + suggestedHtml + catScoresHtml +
                    '</div>' +
                '</div>' +
            '</div>' +
        '</div>';
    chat.appendChild(evalDiv);
    scrollToBottom();
}

// ===== Continue Button =====
function showContinueButton() {
    var chat = document.getElementById('chat-area');
    var wrapper = document.createElement('div');
    wrapper.className = 'continue-btn-wrapper';
    wrapper.id = 'continue-wrapper';
    wrapper.innerHTML = '<button class="btn btn-primary" onclick="handleContinue()">' +
        '<span>Next Question &#x2192;</span>' +
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>' +
        '</button>';
    chat.appendChild(wrapper);
    scrollToBottom();
}

function handleContinue() {
    var wrapper = document.getElementById('continue-wrapper');
    if (wrapper) wrapper.remove();
    getNextQuestion();
}

// ===== Progress Bar =====
function updateProgress(current) {
    var pct = state.totalQuestions > 0 ? (current / state.totalQuestions) * 100 : 0;
    document.getElementById('progress-bar').style.width = pct + '%';
    document.getElementById('progress-text').textContent = current + '/' + state.totalQuestions;
}

// ===== Typing Indicator =====
function showTypingIndicator(text) {
    removeTypingIndicator();
    var chat = document.getElementById('chat-area');
    var div = document.createElement('div');
    div.className = 'typing-indicator';
    div.id = 'typing-indicator';
    div.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-text">' + text + '</span>';
    chat.appendChild(div);
    scrollToBottom();
}

function removeTypingIndicator() {
    var indicator = document.getElementById('typing-indicator');
    if (indicator) indicator.remove();
}

// ===== Input Controls =====
function enableInput() {
    var inputArea = document.getElementById('input-area');
    var input = document.getElementById('answer-input');
    var sendBtn = document.getElementById('send-btn');
    if (inputArea) inputArea.style.display = 'block';
    input.disabled = false;
    sendBtn.disabled = false;
    input.focus();
    state.isProcessing = false;
}

function disableInput() {
    var input = document.getElementById('answer-input');
    var sendBtn = document.getElementById('send-btn');
    input.disabled = true;
    sendBtn.disabled = true;
}

function hideInput() {
    var inputArea = document.getElementById('input-area');
    if (inputArea) inputArea.style.display = 'none';
}

// ===== Keyboard shortcuts =====
document.addEventListener('keydown', function(e) {
    var input = document.getElementById('answer-input');
    if (e.key === 'Enter' && !e.shiftKey && document.activeElement === input) {
        e.preventDefault();
        submitAnswer();
    }
});

// Auto-resize textarea
document.getElementById('answer-input').addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 150) + 'px';
});

// ===== Helper Messages =====
function showCompletionMessage(message) {
    var chat = document.getElementById('chat-area');
    disableInput();
    hideInput();

    var div = document.createElement('div');
    div.className = 'chat-message';
    div.innerHTML = '<div class="chat-avatar ai">&#x1F389;</div>' +
        '<div class="chat-bubble">' +
            '<div class="bubble-content" style="text-align:center; padding:24px;">' +
                '<div style="font-size:48px; margin-bottom:16px;">&#x1F389;</div>' +
                '<div style="font-size:20px; font-weight:600; margin-bottom:8px;">Interview Complete!</div>' +
                '<div style="color:var(--text-secondary);">' + escapeHtml(message) + '</div>' +
                '<button class="btn btn-primary" style="margin-top:20px;" onclick="showSummary()"><span>View Your Results</span></button>' +
            '</div>' +
        '</div>';
    chat.appendChild(div);
    scrollToBottom();
}

function showErrorMessage(message) {
    var chat = document.getElementById('chat-area');
    var div = document.createElement('div');
    div.className = 'chat-message';
    div.innerHTML = '<div class="chat-avatar ai" style="background:var(--danger);">&#x26A0;&#xFE0F;</div>' +
        '<div class="chat-bubble">' +
            '<div class="bubble-content" style="border-color:var(--danger); color:var(--danger);">' + escapeHtml(message) + '</div>' +
        '</div>';
    chat.appendChild(div);
    scrollToBottom();
}

// ===== Summary =====
async function showSummary() {
    showTypingIndicator('Generating your interview summary...');

    try {
        var res = await fetch('/api/session-summary', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: state.sessionId })
        });

        var data = await res.json();
        removeTypingIndicator();

        if (data.error) {
            showErrorMessage(data.error);
            return;
        }

        renderSummary(data.summary);

    } catch (err) {
        removeTypingIndicator();
        console.error('Failed to get summary:', err);
        showErrorMessage('Failed to generate summary.');
    } finally {
        fetch('/api/end-session', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: state.sessionId })
        }).catch(function() {});
    }
}

function renderSummary(summary) {
    showScreen('summary-screen');

    var overall = summary.overall_score || 0;
    var overallColor = overall >= 8 ? 'excellent' : overall >= 6 ? 'good' : 'needs-work';
    var overallLabel = overall >= 8 ? '&#x1F31F; Excellent Performance' : overall >= 6 ? '&#x1F44D; Good Effort' : '&#x1F4AA; Needs Practice';

    var scoreCard = document.getElementById('overall-score-card');
    scoreCard.innerHTML = '<div class="score-number" style="color:var(--' + overallColor + ');">' + overall + '</div>' +
        '<div class="score-label">Overall Score out of 10</div>' +
        '<div class="score-status ' + overallColor + '">' + overallLabel + '</div>';

    var catScoresDiv = document.getElementById('category-scores');
    catScoresDiv.innerHTML = '';
    if (summary.category_scores && Object.keys(summary.category_scores).length > 0) {
        Object.keys(summary.category_scores).forEach(function(cat) {
            var score = summary.category_scores[cat];
            var color = score >= 8 ? 'excellent' : score >= 6 ? 'good' : 'needs-work';
            var pct = (score / 10) * 100;
            var item = document.createElement('div');
            item.className = 'category-score-item';
            item.innerHTML = '<div class="category-score-header">' +
                    '<span class="category-score-name">' + escapeHtml(cat) + '</span>' +
                    '<span class="category-score-value" style="color:var(--' + color + ');">' + score + '/10</span>' +
                '</div>' +
                '<div class="category-score-bar">' +
                    '<div class="category-score-fill ' + color + '" style="width:' + pct + '%;"></div>' +
                '</div>';
            catScoresDiv.appendChild(item);
        });
    }

    var feedbackDiv = document.getElementById('ai-feedback');
    var aiText = summary.ai_feedback || 'Great effort! Keep practicing to improve your interview skills.';
    feedbackDiv.innerHTML = '<h3>&#x1F916; AI Coach Feedback</h3><p>' + escapeHtml(aiText) + '</p>';

    setTimeout(function() {
        document.querySelectorAll('.category-score-fill').forEach(function(el) {
            el.style.width = el.style.width;
        });
    }, 100);
}

// ===== End Interview Early =====
function endInterviewEarly() {
    if (confirm('Are you sure you want to end the interview early?')) {
        state.isComplete = true;
        disableInput();
        showCompletionMessage('Interview ended early.');
    }
}

// ===== Restart =====
function restartInterview() {
    state.sessionId = null;
    state.currentQuestion = null;
    state.isComplete = false;
    state.questionCount = 0;
    state.overallScore = 0;
    state.categoryScores = {};

    document.getElementById('candidate-name').value = 'Candidate';
    document.getElementById('job-role').value = 'Software Engineer';
    document.getElementById('custom-topics').value = '';

    state.selectedCategories = [];
    document.querySelectorAll('.category-card').forEach(function(c) { c.classList.remove('selected'); });
    state.selectedLanguages = [];
    document.querySelectorAll('.language-chip').forEach(function(c) { c.classList.remove('selected'); });
    document.getElementById('language-section').style.display = 'none';

    showSetup();
}

// ===== Utilities =====
function escapeHtml(text) {
    if (!text) return '';
    var div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function scrollToBottom() {
    var chat = document.getElementById('chat-area');
    setTimeout(function() {
        chat.scrollTop = chat.scrollHeight;
    }, 50);
}
