"""Generates role-specific interview questions from resume text using the Gemini API."""

import json
import re

import google.generativeai as genai

QUESTION_PROMPT = """You are an experienced technical interviewer hiring for the role of "{role}".

Below is a candidate's resume. Based on their actual skills, projects, and experience,
generate {n} interview questions that are:
- Specific to the technologies, projects, and skills mentioned in the resume
- A mix of technical and behavioral/experience-based questions
- Appropriate for the target role of "{role}"

Resume:
\"\"\"
{resume}
\"\"\"

Return ONLY a JSON array of {n} question strings, with no extra commentary.
Example format: ["Question 1?", "Question 2?", "Question 3?"]
"""


def generate_questions(api_key: str, resume_text: str, target_role: str, num_questions: int = 5):
    """Call the Gemini API to generate interview questions tailored to a resume."""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = QUESTION_PROMPT.format(role=target_role, n=num_questions, resume=resume_text[:6000])
    response = model.generate_content(prompt)
    raw_text = response.text.strip()

    questions = _parse_json_array(raw_text)
    if not questions:
        # Fallback: split by newlines if the model didn't return clean JSON
        questions = [
            line.strip("-• ").strip()
            for line in raw_text.splitlines()
            if line.strip()
        ][:num_questions]

    return questions[:num_questions]


def _parse_json_array(text: str):
    """Best-effort extraction of a JSON array from a model response."""
    match = re.search(r"\[.*\]", text, re.DOTALL)
    if not match:
        return []
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return []
