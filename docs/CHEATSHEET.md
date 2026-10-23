# Claude Code cheat sheet (one page)

Commands worth knowing for this session. Type them inside a Claude Code session.

| What | How |
|---|---|
| Create a starter CLAUDE.md | `/init` |
| Edit project memory | `/memory` |
| Switch into Plan Mode (read-only planning) | `Shift+Tab` until the mode says plan |
| Stop what it is doing | `Esc` |
| Start a fresh conversation | `/clear` |
| Shrink a long conversation | `/compact` |
| See and manage MCP servers | `/mcp` |
| See and manage subagents | `/agents` |
| List commands | `/help` |

## Working habits
- Give it a way to check itself: run the tests after every change.
- Plan first for anything that touches more than one file.
- Read the diff before you accept it.
- Commit after each working step.
- Never approve access to secrets (.env). Treat third-party MCP servers with care.
