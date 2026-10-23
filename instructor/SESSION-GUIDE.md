# Instructor run of show: Week 1 Saturday, Claude Code (2 hours)

Deck: `W1 Saturday - Claude Code, Build the Interview Coach.pptx`. Learners watch you drive Claude Code; most will not have access, so run the demo on your own machine and point at the repo checkpoint for each step.

## Before class
- Friday: install Claude Code, sign in, copy `checkpoints/00-start/code` to `my-coach`, create the virtual environment, `pip install -r requirements.txt`.
- Run `python scripts/check_setup.py`, then `pytest -q`, then open `http://127.0.0.1:8000/docs`.
- Have each checkpoint folder ready in case you need to jump ahead.

## Orientation and setup (30 min, 8 slides)
- 0:00-0:10 Welcome, program map, why Claude Code, why DSA still matters, how to get the most from the program
- 0:10-0:18 How to follow today (watch first), the agent loop, the four ideas, staying safe
- 0:18-0:30 Setup check; fix problems live

## Demo (90 min)
| Time | Module | What to show | Repo folder |
|---|---|---|---|
| 0:30-0:40 | CLAUDE.md | Ask Claude to explain the codebase; fill the TODOs together | `01-understand-claudemd` |
| 0:40-0:55 | Plan Mode | Plan `GET /progress`; read files, order, risks; approve and save under `plans/` | `02-plan-mode` |
| 0:55-1:25 | Build, test, debug, refactor | Wire `/score`; test "total equals the sum of categories"; it fails because `compute_total()` skips the first category; rank hypotheses before fixing; flatten `format_scorecard()` with tests green | `03-build-test-debug-refactor` |
| 1:25-1:35 | Hooks | PreToolUse blocks reading `.env`; PostToolUse runs ruff and mypy | `04-hooks` |
| 1:35-1:43 | MCP | Run the guides server, register it, fetch the arrays guide | `05-mcp` |
| 1:43-1:51 | Skills | `/report` command and the `dsa-coach` skill; mention subagents | `06-skills-slash-subagents` |
| 1:51-2:00 | Preview and homework | Show `spec.md` and `tasks.md`; brief the homework | `07-spec-driven-dev` |

If you run late, cut the skills demo first, then MCP. Keep the debug step and the `.env` hook; they are the most memorable.

## Homework (about 1.5 hours)
1. Write a spec for a new `/hint` endpoint: why, what, acceptance criteria.
2. Break it into small, testable tasks (like `tasks.md`).
3. Build it with any AI coding tool or by hand, keeping the tests green.
4. Add one rule to CLAUDE.md that you wish the agent had known at the start.
