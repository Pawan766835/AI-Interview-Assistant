# 🤖 AI Interview Assistant

A Streamlit web app that parses an uploaded resume (PDF) and uses the **Gemini API**
to generate role-specific interview questions tailored to the candidate's skills and
experience — then evaluates the candidate's answers with a prompt-engineered pipeline
that returns structured, actionable feedback.

## Features

- **Resume parsing** — upload a PDF resume; text is extracted automatically.
- **Tailored question generation** — Gemini reads the resume and generates interview
  questions specific to the candidate's actual skills and projects (not generic ones).
- **Prompt-engineered evaluation pipeline** — each answer is scored on:
  - Relevance
  - Clarity
  - Technical depth
- **Structured JSON feedback** — every evaluation returns a consistent JSON shape with
  scores, feedback, and one concrete improvement tip.
- **Interview-readiness score** — an overall score across all answered questions, with
  a simple readiness verdict (ready / needs more practice).

## Tech Stack

- **Python**
- **Streamlit** — UI
- **Gemini API** (`google-generativeai`) — question generation + answer evaluation
- **pypdf** — resume PDF parsing
- **Prompt Engineering** — structured prompts that force clean JSON output from the LLM

## Project Structure

```
ai-interview-assistant/
├── app.py                      # Streamlit app (UI + flow)
├── utils/
│   ├── resume_parser.py        # Extracts text from an uploaded PDF resume
│   ├── question_generator.py   # Generates tailored interview questions via Gemini
│   └── evaluator.py            # Scores candidate answers, returns structured JSON
├── requirements.txt
├── .env.example
└── .gitignore
```

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/AI-Interview-Assistant.git
cd AI-Interview-Assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your Gemini API key
Get a free key from [Google AI Studio](https://aistudio.google.com/app/apikey), then either:
- Enter it directly in the app's sidebar when it runs, **or**
- Copy `.env.example` to `.env` and add your key:
  ```
  GEMINI_API_KEY=your_gemini_api_key_here
  ```

### 4. Run the app
```bash
streamlit run app.py
```

## How It Works

1. Upload your resume (PDF).
2. Enter your target role (e.g. "Data Scientist", "AI Engineer").
3. Click **Generate Questions** — Gemini reads your resume and produces questions
   specific to your background.
4. Type an answer to each question and click **Evaluate Answer**.
5. Get instant, structured feedback: relevance / clarity / technical depth scores,
   written feedback, and one actionable improvement tip.
6. See your overall **Interview Readiness Score** once you've answered a few questions.

## Future Improvements

- Support DOCX resumes in addition to PDF
- Voice-based answer input
- Downloadable PDF feedback report
- Support for additional LLM providers

## Author

**Pawan Tripathi**
MCA (AI & Data Science), Graphic Era Hill University
[LinkedIn](https://linkedin.com/in/pawantripathi16)
