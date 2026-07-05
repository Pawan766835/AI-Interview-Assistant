"""Evaluates a candidate's interview answer using a prompt-engineered scoring pipeline."""

import json
import re

import google.generativeai as genai

EVALUATION_PROMPT = """You are an interview coach evaluating a candidate's answer for a "{role}" position.

Question: {question}
Candidate's Answer: {answer}

Score the answer from 1-10 on each of these dimensions:
- relevance: how directly the answer addresses the question
- clarity: how clearly and concisely it is communicated
- technical_depth: how much real technical/practical understanding it shows

Also provide:
- overall_score: a single 1-10 score summarizing the answer
- feedback: 1-2 sentences of specific, constructive feedback
- improvement_tip: one concrete, actionable tip to improve this answer

Return ONLY a JSON object in this exact shape, with no extra text:
{{
  "relevance": <int>,
  "clarity": <int>,
  "technical_depth": <int>,
  "overall_score": <int>,
  "feedback": "<string>",
  "improvement_tip": "<string>"
}}
"""

DEFAULT_RESULT = {
    "relevance": 0,
    "clarity": 0,
    "technical_depth": 0,
    "overall_score": 0,
    "feedback": "Could not evaluate this answer. Please try again.",
    "improvement_tip": "Make sure your answer isn't empty and try re-submitting.",
}


def evaluate_answer(api_key: str, question: str, answer: str, target_role: str) -> dict:
    """Call the Gemini API to score a candidate's answer and return structured feedback."""
    if not answer or not answer.strip():
        return DEFAULT_RESULT

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = EVALUATION_PROMPT.format(role=target_role, question=question, answer=answer)
    response = model.generate_content(prompt)
    raw_text = response.text.strip()

    result = _parse_json_object(raw_text)
    return result if result else DEFAULT_RESULT


def _parse_json_object(text: str):
    """Best-effort extraction of a JSON object from a model response."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        return None
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return None
