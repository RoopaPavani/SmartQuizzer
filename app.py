
import streamlit as st
import openai
import PyPDF2
import docx
import json
import re
import time
import random
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import os
from dotenv import load_dotenv
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import base64
from io import BytesIO

# Load environment variables
load_dotenv()

# Configure OpenAI
openai.api_key = os.getenv('OPENAI_API_KEY')

# Page Configuration
st.set_page_config(
    page_title="SmartQuizzer - AI Quiz Generator",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    animation: fadeIn 0.8s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
}

.score-card {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    padding: 1.5rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0 4px 15px rgba(245, 87, 108, 0.3);
    transition: transform 0.3s ease;
}

.score-card:hover {
    transform: translateY(-5px);
}

.question-card {
    background: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    margin: 1rem 0;
    border-left: 5px solid #667eea;
}

.correct-answer {
    background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
    border-left: 5px solid #28a745;
    padding: 1rem 1.5rem;
    border-radius: 10px;
}

.wrong-answer {
    background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
    border-left: 5px solid #dc3545;
    padding: 1rem 1.5rem;
    border-radius: 10px;
}

.explanation-box {
    background: linear-gradient(135deg, #fff5e6 0%, #ffe8cc 100%) !important;
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 1rem;
    border-left: 5px solid #ff8c00;
    box-shadow: 0 4px 15px rgba(255, 140, 0, 0.15);
}

.explanation-box h4 {
    color: #cc6b00 !important;
    font-weight: 700;
}

.explanation-box p {
    color: #4a3520 !important;
    line-height: 1.6;
}

.explanation-box strong {
    color: #cc6b00 !important;
}

.explanation-box-blue {
    background: linear-gradient(135deg, #e6f3ff 0%, #cce5ff 100%) !important;
    border-left: 5px solid #0066cc;
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 1rem;
}

.explanation-box-green {
    background: linear-gradient(135deg, #e6ffe6 0%, #ccffcc 100%) !important;
    border-left: 5px solid #00aa00;
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 1rem;
}

.explanation-box-purple {
    background: linear-gradient(135deg, #f0e6ff 0%, #e0ccff 100%) !important;
    border-left: 5px solid #7b2fbe;
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 1rem;
}

.stButton>button {
    border-radius: 25px;
    height: 3em;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.stButton>button:hover {
    transform: translateY(-2px);
}

.timer-warning {
    color: #ff6b6b;
    font-weight: bold;
    font-size: 1.3em;
    animation: blink 1s infinite;
}

@keyframes blink {
    0% { opacity: 1; }
    50% { opacity: 0.4; }
    100% { opacity: 1; }
}

.difficulty-badge {
    padding: 0.3rem 1.2rem;
    border-radius: 25px;
    font-weight: bold;
    display: inline-block;
    font-size: 0.9em;
}

.difficulty-easy {
    background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
    color: white;
}

.difficulty-medium {
    background: linear-gradient(135deg, #ffc107 0%, #fd7e14 100%);
    color: white;
}

.difficulty-hard {
    background: linear-gradient(135deg, #dc3545 0%, #e74c3c 100%);
    color: white;
}

.badge-container {
    display: flex;
    justify-content: center;
    gap: 1rem;
    flex-wrap: wrap;
    margin: 1.5rem 0;
}

.badge {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 0.8rem 1.5rem;
    border-radius: 50px;
    font-weight: bold;
    box-shadow: 0 4px 15px rgba(102,126,234,0.4);
}

.badge-gold {
    background: linear-gradient(135deg, #f7971e 0%, #ffd200 100%);
    color: #333;
}

.badge-silver {
    background: linear-gradient(135deg, #bdc3c7 0%, #95a5a6 100%);
}

.badge-bronze {
    background: linear-gradient(135deg, #cd7f32 0%, #b87333 100%);
}

.option-btn {
    display: block;
    width: 100%;
    padding: 0.8rem 1.5rem;
    margin: 0.5rem 0;
    border-radius: 10px;
    border: 2px solid #e0e0e0;
    background: white;
    text-align: left;
    cursor: pointer;
}

.option-btn:hover {
    border-color: #667eea;
    background: #f8f9ff;
}

.option-btn-selected {
    border-color: #667eea;
    background: #e8edff;
}

.option-btn-correct {
    border-color: #28a745;
    background: #d4edda;
}

.option-btn-wrong {
    border-color: #dc3545;
    background: #f8d7da;
}

.result-card {
    background: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    margin: 1rem 0;
}

.floating {
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
    100% { transform: translateY(0px); }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

def init_session_state():

    defaults = {
        'quiz_state': 'setup',
        'questions': [],
        'current_question': 0,
        'score': 0,
        'total_questions': 0,
        'user_answers': [],
        'quiz_completed': False,
        'difficulty': 'medium',
        'user_name': '',
        'user_email': '',
        'question_times': [],
        'topic': '',
        'content': '',
        'show_explanation': False,
        'selected_option': None,
        'answered': False,
        'question_start_time': None,
        'badges_earned': [],
        'perfect_score': False,
        'streak': 0,
        'max_streak': 0,
        'quiz_total_time': 30 * 60,
        'quiz_end_time': None,
        'quiz_auto_submitted': False
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_session_state()


# ==========================================
# FILE PROCESSING
# ==========================================

def extract_text_from_pdf(file) -> str:

    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""

        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        return text

    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return ""


def extract_text_from_txt(file) -> str:

    try:
        return file.read().decode('utf-8')

    except Exception as e:
        st.error(f"Error reading TXT: {str(e)}")
        return ""


def extract_text_from_docx(file) -> str:

    try:
        doc = docx.Document(file)
        text = ""

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        return text

    except Exception as e:
        st.error(f"Error reading DOCX: {str(e)}")
        return ""


def process_uploaded_file(uploaded_file) -> str:

    file_type = uploaded_file.type

    if file_type == "application/pdf":
        return extract_text_from_pdf(uploaded_file)

    elif file_type == "text/plain":
        return extract_text_from_txt(uploaded_file)

    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(uploaded_file)

    else:
        st.error("Unsupported file format. Please upload PDF, TXT, or DOCX.")
        return ""


# ==========================================
# AI QUESTION GENERATION
# ==========================================

def generate_questions_with_openai(
    content: str,
    difficulty: str,
    num_questions: int
) -> List[Dict]:

    try:

        difficulty_prompts = {
            'easy': "basic, fundamental concepts with simple recall questions",
            'medium': "intermediate level, applied concepts with scenario-based questions",
            'hard': "advanced, complex reasoning, analytical questions requiring deep understanding"
        }

        prompt = f"""
        Based on the following content, generate exactly {num_questions} {difficulty} difficulty multiple-choice questions.

        The questions should test {difficulty_prompts[difficulty]} understanding.

        Content: {content[:4000]}

        Format the response as a JSON array with exactly {num_questions} objects.

        Each object must have:
        - "question": string
        - "options": array of 4 strings
        - "correct": integer (0-3 index of correct answer)
        - "explanation": string

        Make sure:
        1. Questions are varied and cover different aspects.
        2. Options are plausible but only one is correct.
        3. Explanations are educational and detailed.
        4. Difficulty level is appropriate.

        Ensure valid JSON.
        """

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert educational quiz generator. Generate high-quality, accurate questions."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2500
        )

        content_response = response.choices[0].message.content

        try:

            json_match = re.search(
                r'\[.*\]',
                content_response,
                re.DOTALL
            )

            if json_match:
                questions = json.loads(json_match.group())
            else:
                questions = json.loads(content_response)

        except json.JSONDecodeError:

            st.warning("Failed to parse AI response. Using fallback questions.")

            questions = generate_fallback_questions(
                content,
                difficulty,
                num_questions
            )

        formatted_questions = []

        for q in questions:

            if all(
                key in q
                for key in ['question', 'options', 'correct', 'explanation']
            ):

                options = q['options']

                if len(options) != 4:
                    continue

                correct = q['correct']

                if not isinstance(correct, int) or correct not in range(4):
                    continue

                formatted_questions.append({
                    'question': q['question'],
                    'options': options,
                    'correct': correct,
                    'explanation': q['explanation'],
                    'difficulty': difficulty
                })

        if not formatted_questions:

            formatted_questions = generate_fallback_questions(
                content,
                difficulty,
                num_questions
            )

        return formatted_questions[:num_questions]

    except Exception as e:

        st.error(f"Error generating questions: {str(e)}")

        return generate_fallback_questions(
            content,
            difficulty,
            num_questions
        )


def generate_fallback_questions(
    content: str,
    difficulty: str,
    num_questions: int
) -> List[Dict]:

    topics = extract_topics(content)

    questions = []

    question_templates = [
        {
            'template': "What is the main concept related to '{topic}'?",
            'options': [
                "Understanding the fundamental principles",
                "Application of theoretical knowledge",
                "Practical implementation strategies",
                "Advanced problem-solving techniques"
            ]
        },
        {
            'template': "Which statement best describes '{topic}'?",
            'options': [
                "It is a basic concept in the field",
                "It requires advanced understanding",
                "It is commonly applied in practice",
                "It is a theoretical framework"
            ]
        }
    ]

    for i in range(min(num_questions, 15)):

        topic = topics[i % len(topics)] if topics else f"Topic {i+1}"

        template = question_templates[
            i % len(question_templates)
        ]

        options = template['options'][:4]

        correct_index = i % 4

        shuffled_options = options.copy()

        random.shuffle(shuffled_options)

        correct_index = shuffled_options.index(
            options[correct_index]
        )

        question = {
            'question': template['template'].format(topic=topic),
            'options': shuffled_options,
            'correct': correct_index,
            'explanation': f"The correct answer is based on understanding '{topic}' as discussed in the provided content.",
            'difficulty': difficulty
        }

        questions.append(question)

    return questions


def extract_topics(content: str) -> List[str]:

    sentences = [
        s.strip()
        for s in content.split('.')
        if len(s.strip()) > 10
    ]

    topics = []

    for sentence in sentences[:30]:

        words = sentence.split()

        if len(words) > 3 and len(words) < 20:

            phrase = ' '.join(words[:4])

            if len(phrase) > 5 and phrase not in topics:
                topics.append(phrase)

    return topics[:10]


# ==========================================
# OVERALL QUIZ TIMER
# ==========================================

@st.fragment(run_every="1s")
def overall_quiz_timer():

    if st.session_state.quiz_state != 'playing':
        return

    if st.session_state.quiz_end_time is None:
        return

    remaining_time = max(
        0,
        int(st.session_state.quiz_end_time - time.time())
    )

    minutes, seconds = divmod(remaining_time, 60)

    if remaining_time <= 60:
        timer_background = "linear-gradient(135deg, #dc3545, #ff6b6b)"
    else:
        timer_background = "linear-gradient(135deg, #667eea, #764ba2)"

    st.markdown(
        f"""
        <div style="
            background: {timer_background};
            padding: 18px;
            border-radius: 15px;
            text-align: center;
            color: white;
            margin-bottom: 20px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        ">
            <h3 style="margin: 0;">⏳ Total Quiz Time Remaining</h3>
            <h1 style="font-size: 45px; margin: 5px 0;">
                {minutes:02d}:{seconds:02d}
            </h1>
            <p style="margin: 0;">
                Complete all questions before time runs out!
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # AUTO SUBMIT WHEN TIME EXPIRES
    if remaining_time <= 0:

        total_questions = len(st.session_state.questions)

        # Mark all unanswered questions as incorrect
        while len(st.session_state.user_answers) < total_questions:

            q_index = len(st.session_state.user_answers)

            question_data = st.session_state.questions[q_index]

            st.session_state.user_answers.append({
                'question': q_index,
                'selected': None,
                'correct': question_data['correct'],
                'is_correct': False,
                'time_taken': 0
            })

            st.session_state.question_times.append(0)

        st.session_state.quiz_completed = True
        st.session_state.quiz_auto_submitted = True
        st.session_state.quiz_state = 'results'
        st.session_state.quiz_end_time = None

        st.rerun(scope="app")


# ==========================================
# SCORE CALCULATION
# ==========================================

def calculate_score(
    user_answers: List[Dict],
    questions: List[Dict]
) -> Dict:

    correct = 0
    total = len(questions)

    difficulty_breakdown = {
        'easy': {'correct': 0, 'total': 0, 'time': []},
        'medium': {'correct': 0, 'total': 0, 'time': []},
        'hard': {'correct': 0, 'total': 0, 'time': []}
    }

    for i, answer in enumerate(user_answers):

        if i < len(questions):

            q = questions[i]

            if answer.get('selected') == q['correct']:
                correct += 1

            diff = q.get('difficulty', 'medium')

            if diff not in difficulty_breakdown:
                diff = 'medium'

            difficulty_breakdown[diff]['total'] += 1

            if answer.get('selected') == q['correct']:
                difficulty_breakdown[diff]['correct'] += 1

            difficulty_breakdown[diff]['time'].append(
                answer.get('time_taken', 0)
            )

    return {
        'total_correct': correct,
        'total_questions': total,

        'percentage': (
            correct / total * 100
            if total > 0 else 0
        ),

        'difficulty_breakdown': difficulty_breakdown,

        'accuracy_by_difficulty': {
            diff: (
                data['correct'] / data['total'] * 100
                if data['total'] > 0 else 0
            )
            for diff, data in difficulty_breakdown.items()
        },

        'avg_time_by_difficulty': {
            diff: (
                sum(data['time']) / len(data['time'])
                if data['time'] else 0
            )
            for diff, data in difficulty_breakdown.items()
        }
    }


# ==========================================
# BADGES
# ==========================================

def get_badges(
    score_percentage: float,
    streak: int,
    perfect_score: bool
) -> List[Dict]:

    badges = []

    if perfect_score:

        badges.append({
            "name": "🏆 Perfect Score",
            "class": "badge-gold",
            "description": "Answered all questions correctly!"
        })

    if score_percentage >= 90:

        badges.append({
            "name": "⭐ Excellence",
            "class": "badge-gold",
            "description": "Outstanding performance!"
        })

    elif score_percentage >= 70:

        badges.append({
            "name": "🌟 Achiever",
            "class": "badge-silver",
            "description": "Great performance!"
        })

    elif score_percentage >= 50:

        badges.append({
            "name": "📚 Learner",
            "class": "badge-bronze",
            "description": "Good effort, keep learning!"
        })

    if streak >= 5:

        badges.append({
            "name": "🔥 Streak Master",
            "class": "badge-gold",
            "description": f"Got {streak} questions right in a row!"
        })

    elif streak >= 3:

        badges.append({
            "name": "💪 Streak Builder",
            "class": "badge-silver",
            "description": f"Got {streak} questions right in a row!"
        })

    if not badges:

        badges.append({
            "name": "🎯 Participant",
            "class": "badge",
            "description": "Thanks for participating!"
        })

    return badges


# ==========================================
# RESET QUIZ
# ==========================================

def reset_quiz():

    st.session_state.quiz_state = 'setup'
    st.session_state.questions = []
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.user_answers = []
    st.session_state.quiz_completed = False
    st.session_state.question_times = []
    st.session_state.show_explanation = False
    st.session_state.selected_option = None
    st.session_state.answered = False
    st.session_state.badges_earned = []
    st.session_state.perfect_score = False
    st.session_state.streak = 0
    st.session_state.max_streak = 0
    st.session_state.question_start_time = None

    st.session_state.quiz_end_time = None
    st.session_state.quiz_total_time = 30 * 60
    st.session_state.quiz_auto_submitted = False


# ==========================================
# HEADER
# ==========================================

def header_component():

    st.markdown("""
    <div class="main-header floating">
        <h1>🧠 SmartQuizzer</h1>
        <h3>Adaptive AI-Based Quiz Generator</h3>
        <p>📚 Upload your study material and test your knowledge with AI-generated questions</p>
        <p style="font-size: 0.9em; opacity: 0.9;">
            ✨ Powered by GPT-3.5 Turbo
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# SETUP SECTION
# ==========================================

def setup_section():

    st.markdown("### 📚 Quiz Setup")

    col1, col2 = st.columns([2, 1])

    with col1:

        uploaded_file = st.file_uploader(
            "📄 Upload Study Material",
            type=['pdf', 'txt', 'docx'],
            help="Upload PDF, TXT, or DOCX files"
        )

        if uploaded_file:

            with st.spinner("📖 Processing file..."):

                content = process_uploaded_file(uploaded_file)

                if content:

                    st.session_state.content = content

                    st.success(
                        f"✅ File processed successfully! ({len(content)} characters)"
                    )

                    with st.expander("📖 Content Preview"):
                        st.text(content[:500] + "...")

                else:
                    st.error("❌ Failed to process file.")

    with col2:

        st.markdown("#### 👤 User Details")

        name = st.text_input(
            "Name",
            placeholder="Enter your name",
            key="setup_name"
        )

        email = st.text_input(
            "Email",
            placeholder="Enter your email",
            key="setup_email"
        )

        st.markdown("#### ⚙️ Quiz Settings")

        difficulty = st.select_slider(
            "Difficulty Level",
            options=['easy', 'medium', 'hard'],
            value='medium'
        )

    num_questions = st.select_slider(
        "Number of Questions",
        options=[5, 10, 15, 20],
        value=10
    )

    if st.button(
        "🚀 Start Quiz",
        type="primary",
        use_container_width=True
    ):

        if not uploaded_file:
            st.error("⚠️ Please upload study material first!")

        elif not name:
            st.error("⚠️ Please enter your name!")

        elif not email:
            st.error("⚠️ Please enter your email!")

        elif not st.session_state.content:
            st.error("⚠️ Uploaded file has no readable content!")

        else:

            with st.spinner("🧠 Generating quiz questions..."):

                st.session_state.user_name = name
                st.session_state.user_email = email
                st.session_state.difficulty = difficulty
                st.session_state.total_questions = num_questions

                content = st.session_state.content

                questions = generate_questions_with_openai(
                    content,
                    difficulty,
                    num_questions
                )

                if questions:

                    st.session_state.questions = questions
                    st.session_state.current_question = 0
                    st.session_state.score = 0
                    st.session_state.user_answers = []

                    st.session_state.quiz_state = 'playing'
                    st.session_state.quiz_completed = False
                    st.session_state.quiz_auto_submitted = False
                    st.session_state.question_times = []

                    st.session_state.show_explanation = False
                    st.session_state.selected_option = None
                    st.session_state.answered = False

                    st.session_state.question_start_time = time.time()

                    # Start fixed 30-minute overall countdown
                    st.session_state.quiz_total_time = 30 * 60
                    st.session_state.quiz_end_time = (
                        time.time() + st.session_state.quiz_total_time
                    )

                    st.rerun()

                else:
                    st.error("❌ Failed to generate questions. Please try again.")


# ==========================================
# QUESTION OPTIONS
# ==========================================

def display_question_options(
    question_data: Dict,
    q_index: int
):

    options = question_data['options']

    selected = st.session_state.selected_option

    cols = st.columns(2)

    for i, option in enumerate(options):

        col_idx = i % 2

        with cols[col_idx]:

            option_key = f"opt_{q_index}_{i}"

            if st.button(
                f"{chr(65 + i)}. {option}",
                key=option_key,
                use_container_width=True,
                disabled=st.session_state.answered
            ):

                if not st.session_state.answered:

                    st.session_state.selected_option = i

                    st.rerun()


# ==========================================
# QUIZ PLAYING SECTION
# ==========================================

def quiz_playing_section():

    if not st.session_state.questions:

        st.error("No questions available. Please restart the quiz.")

        if st.button("🔄 Restart Setup"):

            reset_quiz()
            st.rerun()

        return

    questions = st.session_state.questions

    current_q = st.session_state.current_question

    total_q = len(questions)

    question_data = questions[current_q]

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:

        st.markdown(
            f"### 📝 Question {current_q + 1} of {total_q}"
        )

        progress = current_q / total_q

        st.progress(
            progress,
            text=f"{int(progress * 100)}% Complete"
        )

    with col2:

        difficulty_colors = {
            'easy': '🟢',
            'medium': '🟡',
            'hard': '🔴'
        }

        diff = question_data.get('difficulty', 'medium')

        badge_class = f"difficulty-{diff}"

        st.markdown(
            f"""
            <div class="difficulty-badge {badge_class}">
                {difficulty_colors.get(diff, '')} {diff.title()}
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            f"""
            <div style="
                text-align: center;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 0.5rem;
                border-radius: 10px;
                color: white;
            ">
                <strong>Score: {st.session_state.score}/{total_q}</strong>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        f"""
        <div class="question-card">
            <h4 style='color: #333; margin-bottom: 1rem;'>
                📖 {question_data['question']}
            </h4>
        </div>
        """,
        unsafe_allow_html=True
    )

    display_question_options(
        question_data,
        current_q
    )

    if (
        st.session_state.selected_option is not None
        and not st.session_state.answered
    ):

        col1, col2, col3 = st.columns([1, 1, 1])

        with col2:

            if st.button(
                "✅ Submit Answer",
                type="primary",
                use_container_width=True
            ):

                process_answer(current_q)

    if st.session_state.answered:

        show_answer_feedback(
            current_q,
            question_data
        )

        col1, col2, col3 = st.columns([1, 1, 1])

        with col2:

            if current_q + 1 < total_q:

                if st.button(
                    "➡️ Next Question",
                    type="primary",
                    use_container_width=True
                ):

                    move_to_next_question()

            else:

                if st.button(
                    "🏆 View Results",
                    type="primary",
                    use_container_width=True
                ):

                    st.session_state.quiz_state = 'results'
                    st.session_state.quiz_completed = True
                    st.session_state.quiz_auto_submitted = False
                    st.session_state.quiz_end_time = None

                    st.rerun()


# ==========================================
# PROCESS ANSWER
# ==========================================

def process_answer(current_q: int):

    question_data = st.session_state.questions[current_q]

    selected = st.session_state.selected_option

    correct_index = question_data['correct']

    is_correct = selected == correct_index

    time_taken = (
        time.time() - st.session_state.question_start_time
        if st.session_state.question_start_time is not None
        else 0
    )

    if is_correct:

        st.session_state.score += 1

        st.session_state.streak += 1

        if st.session_state.streak > st.session_state.max_streak:
            st.session_state.max_streak = st.session_state.streak

    else:

        st.session_state.streak = 0

    st.session_state.user_answers.append({

        'question': current_q,
        'selected': selected,
        'correct': correct_index,
        'is_correct': is_correct,
        'time_taken': max(0, time_taken)

    })

    st.session_state.question_times.append(
        max(0, time_taken)
    )

    st.session_state.answered = True

    st.session_state.show_explanation = True

    st.rerun()


# ==========================================
# ANSWER FEEDBACK
# ==========================================

def show_answer_feedback(
    current_q: int,
    question_data: Dict
):

    user_answer = (
        st.session_state.user_answers[-1]
        if st.session_state.user_answers
        else None
    )

    if user_answer:

        is_correct = user_answer['is_correct']

        correct_index = question_data['correct']

        options = question_data['options']

        if is_correct:

            st.markdown("""
            <div class="correct-answer">
                <h4>✅ Correct! 🎉</h4>
                <p>Great job! You selected the right answer.</p>
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown(
                f"""
                <div class="wrong-answer">
                    <h4>❌ Incorrect</h4>
                    <p>
                        The correct answer was:
                        <strong>{options[correct_index]}</strong>
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.info(
            f"⏱️ Time taken: {user_answer['time_taken']:.1f}s"
        )

        st.markdown(
            f"""
            <div class="explanation-box">
                <h4>💡 Explanation</h4>
                <p>{question_data['explanation']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# NEXT QUESTION
# ==========================================

def move_to_next_question():

    st.session_state.current_question += 1

    st.session_state.show_explanation = False

    st.session_state.selected_option = None

    st.session_state.answered = False

    st.session_state.question_start_time = time.time()

    st.rerun()


# ==========================================
# RESULTS SECTION
# ==========================================

def results_section():

    st.markdown("### 🏆 Quiz Results")

    questions = st.session_state.questions

    user_answers = st.session_state.user_answers

    total_q = len(questions)

    score_data = calculate_score(
        user_answers,
        questions
    )

    percentage = score_data['percentage']

    is_perfect = percentage == 100

    if is_perfect:
        st.session_state.perfect_score = True

    badges = get_badges(
        percentage,
        st.session_state.max_streak,
        is_perfect
    )

    st.session_state.badges_earned = badges

    st.markdown("### 🎖️ Badges Earned")

    badge_html = '<div class="badge-container">'

    for badge in badges:

        badge_html += f"""
        <div class="badge {badge['class']}"
             title="{badge['description']}">
            {badge['name']}
        </div>
        """

    badge_html += '</div>'

    st.markdown(
        badge_html,
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(
            f"""
            <div class="score-card">
                <h2>{percentage:.1f}%</h2>
                <p>Overall Score</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #4CAF50, #45a049);
                padding: 1.5rem;
                border-radius: 15px;
                color: white;
                text-align: center;
            ">
                <h2>{score_data['total_correct']}</h2>
                <p>Correct Answers</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        incorrect = (
            score_data['total_questions']
            - score_data['total_correct']
        )

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #f44336, #e53935);
                padding: 1.5rem;
                border-radius: 15px;
                color: white;
                text-align: center;
            ">
                <h2>{incorrect}</h2>
                <p>Incorrect / Unanswered</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:

        avg_time = (
            sum(st.session_state.question_times)
            / len(st.session_state.question_times)
            if st.session_state.question_times
            else 0
        )

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #2196F3, #1976D2);
                padding: 1.5rem;
                border-radius: 15px;
                color: white;
                text-align: center;
            ">
                <h2>{avg_time:.1f}s</h2>
                <p>Avg. Time/Question</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.session_state.quiz_auto_submitted:
        st.info("⏰ Quiz submitted automatically because the total time expired.")
    else:
        st.success("Quiz completed successfully!")

    st.markdown("### 📊 Performance Analysis")

    col1, col2 = st.columns(2)

    with col1:

        diff_data = score_data['accuracy_by_difficulty']

        if diff_data:

            diff_df = pd.DataFrame([

                {
                    'Difficulty': diff.title(),
                    'Accuracy': value
                }

                for diff, value in diff_data.items()

                if (
                    value > 0
                    or score_data['difficulty_breakdown'][diff]['total'] > 0
                )

            ])

            if not diff_df.empty:

                fig = px.bar(
                    diff_df,
                    x='Difficulty',
                    y='Accuracy',
                    color='Difficulty',
                    title='Accuracy by Difficulty Level',
                    labels={'Accuracy': 'Accuracy (%)'},
                    range_y=[0, 100],
                    color_discrete_map={
                        'Easy': '#28a745',
                        'Medium': '#ffc107',
                        'Hard': '#dc3545'
                    }
                )

                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(size=12)
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

    with col2:

        time_data = score_data['avg_time_by_difficulty']

        if time_data:

            time_df = pd.DataFrame([

                {
                    'Difficulty': diff.title(),
                    'Average Time (s)': value
                }

                for diff, value in time_data.items()

                if score_data['difficulty_breakdown'][diff]['total'] > 0

            ])

            if not time_df.empty:

                fig = px.bar(
                    time_df,
                    x='Difficulty',
                    y='Average Time (s)',
                    color='Difficulty',
                    title='Average Time by Difficulty',
                    color_discrete_map={
                        'Easy': '#28a745',
                        'Medium': '#ffc107',
                        'Hard': '#dc3545'
                    }
                )

                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(size=12)
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

    # QUESTION REVIEW
    st.markdown("### 📝 Question Review")

    for i, q in enumerate(questions):

        answer = (
            user_answers[i]
            if i < len(user_answers)
            else {
                'selected': None,
                'time_taken': 0,
                'is_correct': False
            }
        )

        with st.expander(
            f"Question {i+1}: {q['question'][:100]}..."
        ):

            st.markdown(
                f"**Question:** {q['question']}"
            )

            for j, option in enumerate(q['options']):

                if j == q['correct']:

                    prefix = "✅ "
                    color = "green"

                elif (
                    j == answer['selected']
                    and answer['selected'] != q['correct']
                ):

                    prefix = "❌ "
                    color = "red"

                else:

                    prefix = "   "
                    color = "black"

                st.markdown(
                    f"<span style='color: {color};'>{prefix}{option}</span>",
                    unsafe_allow_html=True
                )

            if answer['selected'] is None:

                st.warning(
                    "⏰ No answer provided. Time expired or question unanswered."
                )

            elif answer['selected'] == q['correct']:

                st.success("✅ Correct!")

            else:

                st.error(
                    f"❌ Your answer: {q['options'][answer['selected']]}"
                )

            st.markdown(
                f"""
                <div class="explanation-box">
                    <strong>💡 Explanation:</strong>
                    {q['explanation']}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"⏱️ Time taken: {answer['time_taken']:.1f}s"
            )

    # ACTION BUTTONS
    col1, col2, col3 = st.columns(3)

    with col1:

        results_data = {

            'user_name': st.session_state.user_name,
            'user_email': st.session_state.user_email,
            'difficulty': st.session_state.difficulty,
            'score': score_data['total_correct'],
            'total_questions': score_data['total_questions'],
            'percentage': percentage,
            'avg_time': avg_time,
            'badges': [b['name'] for b in badges],
            'questions': questions,
            'answers': user_answers

        }

        json_str = json.dumps(
            results_data,
            indent=2
        )

        st.download_button(
            label="📥 Download Results",
            data=json_str,
            file_name=f"quiz_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

    with col2:

        if st.button(
            "📊 View Detailed Analysis",
            use_container_width=True
        ):

            st.info(
                "Check the charts above for detailed performance analysis!"
            )

    with col3:

        if st.button(
            "🔄 Start New Quiz",
            type="primary",
            use_container_width=True
        ):

            reset_quiz()

            st.rerun()


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    header_component()

    # SIDEBAR
    with st.sidebar:

        st.markdown("### ℹ️ About SmartQuizzer")

        st.markdown("""
        SmartQuizzer is an adaptive AI-powered quiz generator that:

        - 📄 Creates questions from study material
        - 🎯 Adapts difficulty to your level
        - ⏱️ Challenges you with timed questions
        - ⏳ Provides an overall quiz countdown
        - 📊 Provides performance insights
        - 💡 Gives AI-generated explanations
        - 🏆 Awards badges for achievements
        """)

        st.markdown("---")

        if st.session_state.quiz_state != 'setup':

            st.markdown("### 📊 Current Session")

            st.markdown(
                f"**User:** {st.session_state.user_name}"
            )

            st.markdown(
                f"**Difficulty:** {st.session_state.difficulty.title()}"
            )

            st.markdown(
                f"**Questions:** {len(st.session_state.questions)}"
            )

            st.markdown(
                f"**Score:** {st.session_state.score}/{len(st.session_state.questions)}"
            )

            if st.session_state.max_streak > 0:

                st.markdown(
                    f"**🔥 Best Streak:** {st.session_state.max_streak}"
                )

            if st.button(
                "🔄 Reset Session",
                use_container_width=True
            ):

                reset_quiz()

                st.rerun()

        st.markdown("---")

        st.markdown("### 🔧 Technical Details")

        st.markdown("""
        - **AI Model:** GPT-3.5-Turbo
        - **Framework:** Streamlit
        - **Language:** Python
        - **Version:** 2.0
        """)

    # MAIN CONTENT

    if st.session_state.quiz_state == 'setup':

        setup_section()

    elif st.session_state.quiz_state == 'playing':

        if not st.session_state.quiz_completed:

            # Overall 30-minute countdown
            overall_quiz_timer()

            quiz_playing_section()

        else:

            results_section()

    elif st.session_state.quiz_state == 'results':

        results_section()


if __name__ == "__main__":
    main()
