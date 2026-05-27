# Claude Code, Agent SDK, and Anthropic API

Quick orientation for questions about the broader Claude ecosystem. For deep / current details, follow the doc URLs at the bottom — these can move faster than this file.

## Claude Code (the CLI)

Anthropic's terminal-based coding agent. Developers run `claude` in their repo and delegate tasks. Key surfaces:

- **Slash commands** — `/init`, `/review`, `/security-review`, custom commands defined as Markdown files in `.claude/commands/`. Skills are exposed as slash commands too.
- **Hooks** — shell scripts that run on lifecycle events (PreToolUse, PostToolUse, Stop, etc.). Configured in `.claude/settings.json`.
- **MCP servers** — external tool providers (stdio, SSE, or HTTP). Listed in `.claude/settings.json` under `mcpServers`.
- **Settings** — `~/.claude/settings.json` (user) and `.claude/settings.json` (project). Project overrides user.
- **Memory** — `CLAUDE.md` at project root is loaded into context every session. Subdir `CLAUDE.md` files are loaded when files in that subdir are read.
- **Plugins** — installable bundles of skills, MCPs, hooks, and commands. Distributed as `.plugin` files via marketplaces.
- **Subagents** — Claude Code can spawn subagents via the Task tool. Defined in `.claude/agents/` with frontmatter declaring tools and description.
- **Permissions** — tool calls require approval by default; configure auto-approve patterns in settings.

If the user asks about Claude Code specifics, the canonical source is `docs.claude.com/en/docs/claude-code/`.

## Claude Agent SDK

A TypeScript/Python SDK for building custom agents on top of the same engine that powers Claude Code. Lets developers compose tools, MCPs, and custom logic into bespoke agents.

- Python: `pip install claude-agent-sdk`
- TS: `npm install @anthropic-ai/claude-agent-sdk`

For current API surface, see `docs.claude.com/en/docs/agent-sdk/`.

## Anthropic API (Claude Platform)

REST API for direct model access. Common patterns:

- **Models** — current set includes Claude Opus 4.6 (`claude-opus-4-6`), Sonnet 4.6 (`claude-sonnet-4-6`), Haiku 4.5 (`claude-haiku-4-5-20251001`). Confirm against `docs.claude.com/en/docs/about-claude/models/` for the latest.
- **Tool use** — define tools in the request; Claude returns `tool_use` blocks; you execute and return `tool_result`.
- **Prompt caching** — cache portions of the prompt for cheaper repeat calls.
- **Extended thinking** — `thinking` parameter exposes the model's reasoning trace.
- **MCP** — the API supports MCP-style tool definitions; same shape Claude Code uses.

Docs: `docs.claude.com/en/api/`.

## Plugins and marketplaces

A plugin is a `.plugin` file (really a zip) containing some combination of `skills/`, `commands/`, `agents/`, `hooks/`, and `plugin.json` manifest. Plugins can ship MCP server references. Cowork has plugin management skills (`cowork-plugin-management:create-cowork-plugin` and `cowork-plugin-management:cowork-plugin-customizer`).

Marketplaces are collections of plugins. Users browse, install, and customize from there.

## How Claude Code, Cowork, and Claude.ai differ

| Surface       | Subagents | Browser/display | File system access | Best for                                  |
| ------------- | --------- | --------------- | ------------------ | ----------------------------------------- |
| Claude Code   | Yes       | Local           | Full (in repo)     | Coding, repo-scoped agents                |
| Cowork        | Yes       | Headless        | Sandboxed + user folder mount | Cross-app workflows, non-coders |
| Claude.ai     | No        | Browser-rendered| No (artifact sandbox only)    | One-off chats, artifacts        |

When writing a skill that needs to work across surfaces, account for these differences (e.g., `--static` HTML output instead of opening a browser in Cowork).

## Knowing the model you're running on

The current session's model is identified in the system prompt's `<env>` section (`Model: ...`). When invoking optimization tools like `run_loop.py` for skill descriptions, use this exact model ID so the trigger test matches what the user actually sees.

## Canonical docs

- Claude Code: https://docs.claude.com/en/docs/claude-code/overview
- Agent SDK: https://docs.claude.com/en/docs/agent-sdk/overview
- API: https://docs.claude.com/en/api/getting-started
- MCP spec: https://modelcontextprotocol.io/
- Support: https://support.claude.com/
- Status: https://status.anthropic.com/

When a question is about something likely to have changed since training cutoff (May 2025), web-search the docs site rather than answering from memory.
