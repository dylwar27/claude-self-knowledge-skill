# Cowork Environment Reference

The single most common source of confusion: **the file tools and the shell see the same files at different paths.** Get this right and most "I can't find that file" problems vanish.

## Path mapping (memorize this)

| What the file tools see                                                          | What bash sees                                  | Purpose                                                          |
| -------------------------------------------------------------------------------- | ----------------------------------------------- | ---------------------------------------------------------------- |
| `/Users/<user>/Library/.../local_<id>/outputs`                                   | `/sessions/<session>/mnt/outputs/`              | Working dir + final deliverables. Write here.                    |
| `/Users/<user>/Library/.../local_<id>/uploads`                                   | `/sessions/<session>/mnt/uploads/`              | User-uploaded files. Read-only.                                  |
| `/var/folders/.../claude-hostloop-plugins/<hash>/skills`                         | `/sessions/<session>/mnt/.claude/skills/`       | Bundled skills. Read-only.                                       |

The exact prefixes are in the system prompt's "Shell access" section — check there if you forget. The principle: **file tool paths are host-style (macOS), bash paths are sandbox-style (Linux mount).**

When a user asks "where did you save that?" — answer with the host path (the `/Users/...` one). When you run a shell command on a file you just wrote, translate to the sandbox path.

## Bash sandbox

- Each `mcp__workspace__bash` call is independent — no `cd`, no env vars carry over. Always use absolute paths.
- The workspace boots in the background. First call may return "Workspace still starting" — wait a few seconds and retry.
- Pre-installed: Python 3, Node, npm, common CLI tools. Ubuntu 22 base.
- Allowlisted network access (so `pip install`, `npm install`, `curl` to allowlisted hosts works).
- **Python pip:** ALWAYS use `pip install <pkg> --break-system-packages` — the system Python is externally managed.
- **Forbidden:** using `curl`, `wget`, `requests`, etc. to fetch web pages as a workaround for `mcp__workspace__web_fetch` restrictions. Those restrictions exist for legal reasons and apply to all fetching methods.

## File tools vs. bash — when to use which

- **Read / Write / Edit (file tools):** prefer for any file operation. Faster, no sandbox boot delay, no path translation needed.
- **Bash:** for running code, package installs, multi-file ops with shell globs, `ls` on directories (file tools can't list directories), and anything requiring the Linux toolchain.

If something seems broken, check whether you're using the right path style for the tool — that's the bug 80% of the time.

## File creation strategy

- **Working drafts and scratch:** `/Users/.../outputs/` (the path in the env section). This is where you iterate.
- **Final deliverables:** also `/Users/.../outputs/`. This folder is what the user sees and can access via `computer://` links.
- The user does NOT see anything outside the outputs folder. Don't write final files anywhere else.
- Share via `[descriptive label](computer:///absolute/path/to/file)` — never raw `/sessions/...` paths (those look like backend leaks).

If the user has not selected a folder (check the env section: `User selected a folder: no/yes`), use the outputs folder and acknowledge you don't have access to their broader filesystem. To request folder access: `mcp__cowork__request_cowork_directory`.

## Deferred tools — how to load them

Many tools (TaskCreate, WebSearch, all MCP server tools, computer-use, Claude-in-Chrome) appear in system reminders by name only — their schemas are NOT loaded. Calling them directly fails with `InputValidationError`.

To load a tool's schema before calling it, use `ToolSearch`:

- **Exact selection:** `{ query: "select:TaskCreate,TaskUpdate", max_results: 5 }`
- **Keyword/bulk:** `{ query: "computer-use", max_results: 30 }` — matches the server-name substring across all tools in that MCP server. Use this for whole toolkits.

Load in bulk, not one-by-one. For computer-use or Claude-in-Chrome, fetching the entire toolkit in a single `ToolSearch` call is the right move — `select:` per-tool wastes turns.

## Computer use — tiers and apps

Before any computer-use action, call `mcp__computer-use__request_access` with the apps you need. Apps are granted at one of three tiers:

| Tier   | Examples                                  | What you can do                                                      |
| ------ | ----------------------------------------- | -------------------------------------------------------------------- |
| `read` | Browsers (Safari, Chrome, Firefox, Arc)   | Screenshot only. No clicks/typing. For web tasks, use Chrome MCP.    |
| `click` | Terminals, IDEs (VS Code, JetBrains)     | Left-click only. No typing, right-click, drag, or modifier-clicks.   |
| `full` | Everything else (Notes, Finder, Maps, …)  | No restrictions.                                                     |

If a tier-`read` app is frontmost, `left_click` returns an error. If tier-`click`, `type` and `right_click` error. The errors tell you what to do instead. `open_application` works at any tier.

For web apps, prefer **Claude-in-Chrome** MCP (`mcp__Claude_in_Chrome__*`) over computer-use — DOM-aware, much faster than clicking pixels. Load via `ToolSearch` with `{ query: "chrome", max_results: 20 }`.

## Scheduled tasks

`mcp__scheduled-tasks__create_scheduled_task` runs work later or repeatedly. Use cron expressions for recurring (`"0 6 * * *"` = daily 6am) or `fireAt` for one-shot future runs.

Reach for it when the user says "every morning", "remind me in an hour", "each Monday", or after delivering something naturally recurring (daily briefing, weekly digest) — offer it proactively.

Don't schedule one-off tasks the user wants done now.

## Artifacts

`mcp__cowork__create_artifact` saves a self-contained HTML page that persists across sessions and re-fetches connector data on each open. Think: a status page the user can re-open tomorrow.

Inside the artifact, three APIs are available:
- `window.cowork.callMcpTool(name, args)` — call any connector tool listed in `mcp_tools`
- `window.cowork.askClaude(prompt, data[])` — quick Haiku inference for summaries/classification
- `window.cowork.runScheduledTask(taskId)` — trigger a user scheduled task (needs userActivation)

Reads are cached transparently. Header already has a Reload button — don't build your own. CDN-loaded libraries are limited to Chart.js, Grid.js, and Mermaid; anything else must be inline. `localStorage` works across reloads.

Offer an artifact proactively when you just rendered a list/table from a connector — the user will likely want to come back to it.

## MCP registry — finding more capabilities

If the user wants to do something and no connected tool fits:

1. `mcp__mcp-registry__search_mcp_registry` — search the registry for a matching connector
2. `mcp__mcp-registry__suggest_connectors` — surface the suggestion to the user
3. Only fall back to Claude-in-Chrome if no connector exists

This applies to anything that sounds like a third-party app or service (Slack, Asana, Linear, GDrive, PagerDuty, Canva, etc.) — even if the user just describes the task without naming the tool.

## Citations

When the answer is built from MCP tool output or local files with linkable references, end the response with a `Sources:` section: `[Title](URL)`. Required for connector-backed answers.
