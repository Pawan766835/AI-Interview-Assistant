"""
AI Interview Assistant
----------------------
A Streamlit app that:
1. Parses an uploaded resume (PDF)
2. Uses the Gemini API to generate role-specific interview questions
   tailored to the candidate's skills and experience
3. Evaluates the candidate's answers with a prompt-engineered pipeline
   that returns structured JSON feedback (relevance, clarity, technical depth)
4. Shows a per-question and overall interview-readiness score with
   actionable improvement tips
"""

import json
import os

import streamlit as st
from dotenv import load_dotenv

from utils.resume_parser import extract_text_from_pdf
from utils.question_generator import generate_questions
from utils.evaluator import evaluate_answer

load_dotenv()

st.set_page_config(page_title="AI Interview Assistant", page_icon="🤖", layout="centered")

st.title("🤖 AI Interview Assistant")
st.caption("Upload your resume, get tailored interview questions, and get instant feedback on your answers.")

# --- Sidebar: API key + role ---
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        value=os.getenv("GEMINI_API_KEY", ""),
        help="Get a free key from https://aistudio.google.com/app/apikey",
    )
    target_role = st.text_input("Target Role", value="Data Scientist")
    num_questions = st.slider("Number of questions", min_value=3, max_value=10, value=5)

# --- Session state ---
if "questions" not in st.session_state:
    st.session_state.questions = []
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "feedback" not in st.session_state:
    st.session_state.feedback = {}

# --- Step 1: Resume upload ---
st.subheader("1. Upload your resume")
resume_file = st.file_uploader("Upload resume (PDF)", type=["pdf"])

resume_text = ""
if resume_file is not None:
    resume_text = extract_text_from_pdf(resume_file)
    with st.expander("Preview extracted resume text"):
        st.text(resume_text[:3000])

# --- Step 2: Generate questions ---
st.subheader("2. Generate interview questions")
if st.button("Generate Questions", disabled=not (resume_file and api_key)):
    with st.spinner("Generating role-specific questions..."):
        st.session_state.questions = generate_questions(
            api_key=api_key,
            resume_text=resume_text,
            target_role=target_role,
            num_questions=num_questions,
        )
        st.session_state.answers = {}
        st.session_state.feedback = {}

if not api_key:
    st.info("Enter your Gemini API key in the sidebar to get started.")

# --- Step 3: Answer + evaluate ---
if st.session_state.questions:
    st.subheader("3. Answer the questions")
    for i, q in enumerate(st.session_state.questions):
        st.markdown(f"**Q{i + 1}. {q}**")
        answer = st.text_area(f"Your answer to Q{i + 1}", key=f"answer_{i}", height=100)
        st.session_state.answers[i] = answer

        if st.button(f"Evaluate Answer {i + 1}", key=f"eval_{i}"):
            with st.spinner("Scoring your answer..."):
                result = evaluate_answer(
                    api_key=api_key,
                    question=q,
                    answer=answer,
                    target_role=target_role,
                )
                st.session_state.feedback[i] = result

        if i in st.session_state.feedback:
            fb = st.session_state.feedback[i]
            st.progress(fb.get("overall_score", 0) / 10)
            col1, col2, col3 = st.columns(3)
            col1.metric("Relevance", f"{fb.get('relevance', 0)}/10")
            col2.metric("Clarity", f"{fb.get('clarity', 0)}/10")
            col3.metric("Technical Depth", f"{fb.get('technical_depth', 0)}/10")
            st.markdown(f"**Feedback:** {fb.get('feedback', '')}")
            st.markdown(f"**Improvement tip:** {fb.get('improvement_tip', '')}")
        st.divider()

    # --- Overall readiness score ---
    if st.session_state.feedback:
        scores = [f["overall_score"] for f in st.session_state.feedback.values() if "overall_score" in f]
        if scores:
            avg = sum(scores) / len(scores)
            st.subheader("📊 Interview Readiness Score")
            st.metric("Overall Score", f"{avg:.1f} / 10")
            if avg >= 8:
                st.success("You're interview-ready! Strong, confident answers.")
            elif avg >= 5:
                st.warning("Good foundation — a bit more practice on depth and clarity will help.")
            else:
                st.error("Needs more preparation — review the improvement tips above.")
