"""PreToolUse hook — stop Claude Code from reading .env (your secrets).

Fires before a tool runs. Exit 0 = allow, exit 2 = BLOCK (stderr is shown to Claude).
Covers BOTH ways Claude might read the file:
  * the Read tool  -> tool_input.file_path
  * a Bash command -> tool_input.command  (e.g. `cat .env`, `type .env`)
The committed `.env.example` template stays readable.
"""
import json
import sys

payload = json.load(sys.stdin)
tool_input = payload.get("tool_input") or {}
target = f"{tool_input.get('file_path', '')} {tool_input.get('command', '')}"

if ".env" in target and ".env.example" not in target:
    print("Blocked: .env holds secrets (e.g. OPENAI_API_KEY) and must not be read.",
          file=sys.stderr)
    sys.exit(2)

sys.exit(0)
