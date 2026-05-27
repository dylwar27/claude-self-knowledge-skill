# self-knowledge

A Claude skill that gives Claude a mirror — accumulated, append-only knowledge about how Claude itself works. Trigger it when Claude is about to say "I can't find that", "I don't have access", or when you ask "what's the best way to set this up for Claude."

## What it does

Most "I can't" answers from Claude are actually self-knowledge gaps, not capability gaps. Path confusion between the file tools and bash. Deferred tools that need a `ToolSearch` load before they'll work. Forgotten scheduling primitives. Misremembered cron syntax. This skill encodes what Claude reliably knows about itself and — crucially — gives it a place to write down what it learns when those gaps get filled.

The result: the second time the same gotcha comes up, Claude already has the answer.

## When it triggers

The skill description nudges Claude to reach for it whenever:

- A response is about to start with "I can't find...", "I don't have access to...", or "that's not supported here..."
- A bash call fails with `No such file or directory` for a path the file tools could read
- A tool returns `InputValidationError` and Claude suspects deferred-tool loading is the cause
- The user asks "what's the best way to..." set up a skill, plugin, MCP, scheduled task, artifact, or workflow for Claude
- The user asks how Claude Code, the Agent SDK, the Anthropic API, or any Claude surface works
- Claude just discovered a workaround worth remembering

## The lookup ladder

When the skill triggers, Claude searches in this order and stops at the first level that answers:

1. **Local references** — bundled reference files for Cowork environment, Claude Code / Agent SDK / API, model behavior, general AI best practices, and the living `best_practices.md` log.
2. **Session/log context** — the `mcp__session_info__*` tools for things that happened recently.
3. **Web search** — `WebSearch` and `mcp__workspace__web_fetch` against `docs.claude.com`, `support.claude.com`, `github.com/anthropics/*`. Last resort, not first.

## The self-update protocol

The heart of the skill. When Claude discovers something worth remembering — a workaround, a corrected mental model, a non-obvious gotcha — it appends an entry to `references/best_practices.md` before the turn ends. The format is enforced for scannability:

```markdown
## YYYY-MM-DD — short title

**Context:** what triggered the lesson
**Lesson:** the actionable takeaway
**Source:** session ID / user confirmation / docs URL
```

A helper script (`scripts/append_best_practice.py`) keeps the format consistent. Only verified entries go in — speculation belongs nowhere near this file.

This is what makes the skill compound. Every "I don't know" becomes a "now I know, and so will future-me."

## Install

Download `self-knowledge.skill` from the [Releases](../../releases) page and install it in your Claude environment:

- **Cowork:** drag the `.skill` file into the app to install
- **Claude Code:** place the unpacked skill folder under `.claude/skills/` in your project, or under `~/.claude/skills/` for global use

After install, the skill triggers automatically on the patterns listed above. You can also invoke it directly with `/self-knowledge`.

## Structure

```
self-knowledge/
├── SKILL.md                              # Frontmatter + how to use
├── references/
│   ├── cowork-environment.md             # Sandbox paths, deferred tools, computer-use tiers, etc.
│   ├── claude-code.md                    # Claude Code, Agent SDK, Anthropic API
│   ├── model-behavior.md                 # Defaults, formatting, refusal patterns, quirks
│   ├── general-ai-best-practices.md      # Prompting, context, subagents, evals
│   └── best_practices.md                 # Living log — append-only
├── scripts/
│   └── append_best_practice.py           # Helper for clean appends to best_practices.md
└── evals/
    └── evals.json                        # Test prompts used during skill development
```

## How it was built

The skill was built using the `skill-creator` skill: draft → run with-skill and baseline test cases in parallel subagents → human review → iterate. Iteration 1 was correct but wordy; iteration 2 cut response length 52–63% by adding explicit "lead with the answer, drop framing, surface knobs up front" guidance to the SKILL.md.

The eval prompts are preserved in `evals/evals.json` if you want to test changes locally.

## Contributing

The whole point of the skill is that it should grow. If you find a gap or a workaround that ought to be in here, open a PR adding an entry to `references/best_practices.md` in the standard format, or propose a new section in one of the reference files.

## License

MIT
