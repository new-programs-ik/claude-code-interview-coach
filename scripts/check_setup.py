"""Setup check for the DSA Interview Coach.

Run it from the folder you copied (my-coach):

    python scripts/check_setup.py

It only reads your environment; it does not install or change anything.
"""
import importlib.util
import shutil
import sys

problems = 0


def ok(msg: str) -> None:
    print(f"[ok]   {msg}")


def warn(msg: str) -> None:
    print(f"[warn] {msg}")


def fail(msg: str) -> None:
    global problems
    problems += 1
    print(f"[FAIL] {msg}")


if sys.version_info >= (3, 11):
    ok(f"Python {sys.version_info.major}.{sys.version_info.minor}")
else:
    fail(f"Python 3.11 or newer is needed (found {sys.version_info.major}.{sys.version_info.minor})")

required = [("fastapi", "web framework"), ("uvicorn", "server"), ("pydantic", "validation"),
            ("pytest", "tests"), ("httpx", "test client")]
for name, why in required:
    if importlib.util.find_spec(name):
        ok(f"{name} ({why})")
    else:
        fail(f"{name} is missing ({why}). Run: pip install -r requirements.txt")

later = [("ruff", "used in the hooks demo"), ("mypy", "used in the hooks demo"),
         ("fastmcp", "used in the MCP demo")]
for name, why in later:
    if importlib.util.find_spec(name):
        ok(f"{name} ({why})")
    else:
        warn(f"{name} not installed ({why}); only needed for that part")

if shutil.which("claude"):
    ok("Claude Code CLI found")
else:
    warn("Claude Code CLI not found. That is fine if you are only watching the demo.")

print()
print("Everything the app needs is in place." if not problems
      else f"{problems} problem(s) to fix before the session.")
sys.exit(1 if problems else 0)
