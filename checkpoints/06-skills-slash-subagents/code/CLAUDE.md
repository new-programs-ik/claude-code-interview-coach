# CLAUDE.md — DSA & System Design Interview Coach

> Claude Code reads this file at the start of every session. It's how you onboard
> the agent to THIS project — the way a senior engineer briefs a new hire.
> *(Completed in Module 1.)*

## What we're building
A small FastAPI app that runs coached DSA problems and system-design walkthroughs
and scores the answers against a 5-dimension rubric. Favour **clarity over
cleverness** — every line should be explainable in an interview.

## Stack
- Python 3.11+, **FastAPI** (served by uvicorn), **Pydantic v2**
- Data: plain **JSON files** in `data/` — no database
- Scoring: an offline **mock** scorer, or the **OpenAI API** when a key is set
  (the model id lives in one constant, `app/config.MODEL_ID`)
- Tests: **pytest** — never call the network in a test

## Project layout
- `app/` — the application: `main.py` (routes), `models.py` (Pydantic schemas),
  `data.py` (JSON load/save), `scoring.py` (mock + OpenAI scorer), `config.py`.
- `data/` — `questions.json` (problem bank), `rubric.md` (5-dimension rubric),
  `results.json` (scored attempts).
- `resources/` — DSA pattern guides + a system-design guide; also served over MCP.
- `tests/` — pytest suites.

## Conventions
- Type-hint everything; keep functions small and named for what they do.
- All LLM prompts live as named constants in `scoring.py` — never inline strings.
- Load the rubric from `data/rubric.md` — don't duplicate its text in code.

## Guardrails for you, the agent
- Show me the plan before large changes, and the diff before applying.
- Build in small steps: one feature -> run it -> test it -> commit.
- If something fails, tell me the root cause and the smallest fix first.
- Never commit `.env` or any secret (they're in `.gitignore`).

## How to run
```
python -m venv .venv
.venv\Scripts\activate            # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
uvicorn app.main:app --reload     # open http://127.0.0.1:8000/docs
pytest -q
```
