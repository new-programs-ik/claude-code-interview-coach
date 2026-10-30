# Claude Code session: build an interview coach

Material for the first Claude Code session: building a small DSA and System Design Interview Coach with Claude Code.

Repo: https://github.com/new-programs-ik/claude-code-interview-coach

| Folder | What it is |
|---|---|
| `checkpoints/` | The project at each stage (00 start to 08 ship). Each `code/` folder is complete and runnable |
| `docs/CHEATSHEET.md` | One-page Claude Code cheat sheet |
| `scripts/check_setup.py` | Read-only setup check (Python, packages, Claude Code on PATH) |

The instructor drives Claude Code in class. Follow along in your own copy if you can, and repeat any step afterwards with Claude Code or another AI coding tool.

---

# DSA & System Design Interview Coach

A tiny FastAPI app you build step by step with **Claude Code** — learning the tool as you
go (Plan Mode, testing, debugging, hooks, MCP, skills, spec-driven development). By the
end you have a working coach that serves practice problems and scores your answers.

## Quick start
```
cp -r checkpoints/00-start/code my-coach     # Windows: xcopy /E /I checkpoints\00-start\code my-coach
cd my-coach
pip install -r requirements.txt
python ../scripts/check_setup.py             # optional: confirms your setup
uvicorn app.main:app --reload                # open http://127.0.0.1:8000/docs
pytest -q
```

Each `checkpoints/<module>/code/` folder is a complete, runnable snapshot — if you fall
behind, copy that module's `code/` over your `my-coach/` and continue.

No API key needed to start — the app scores answers with an offline mock.
