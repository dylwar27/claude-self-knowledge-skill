---
name: self-knowledge
description: Self-orienting reference for how Claude itself works — environment paths, sandbox vs. host filesystem mappings, deferred tool loading, computer-use tiers, Claude Code / Agent SDK / API mechanics, model behavior quirks, and accumulated workaround best practices. Use this skill whenever you (Claude) are about to say "I can't find...", "I don't have access to...", "that's not possible here...", or whenever the user asks "what's the best way to..." set something up for Claude, configure a skill/plugin/MCP, or work around a Claude limitation. Also trigger on questions about Claude Code features, Agent SDK, Anthropic API patterns, sandbox/bash behavior, file path confusion, or "why is Claude doing X." Consult this BEFORE giving up on a task or guessing — the answer is often in here, and if it's not, this skill knows where to look and how to record what was learned for next time.
---

# Self-Knowledge

This skill is Claude's mirror. When something feels off — a path doesn't resolve, a tool errors, a capability seems missing, the user asks "what's the best way to set this up for Claude" — consult this skill first. It encodes what Claude reliably knows about itself, where the gaps usually are, and how to fill them without flailing.

## When to invoke (trigger patterns)

Reach for this skill when any of these are true:

- About to tell the user "I can't find X" / "I don't have access to Y" / "that's not supported"
- A bash command failed with `No such file or directory` for a path the file tools could read
- A tool returned `InputValidationError` or "tool not found" and you suspect a deferred-tool / loading issue
- The user asked "what's the best way to..." set up a skill, plugin, MCP, scheduled task, artifact, or workflow for Claude
- The user asked how Claude Code, the Agent SDK, the Anthropic API, or any Claude surface works
- You're about to guess at a file path, environment variable, or sandbox behavior
- The user is debugging Claude itself (why did it do X, why didn't it use tool Y)
- You just discovered a workaround worth remembering for next time

Don't trigger for ordinary coding tasks, general writing, or unrelated knowledge questions.

## The lookup ladder

Search in this order. Stop at the first level that answers the question — don't burn turns going to the web if the answer is on disk.

### 1. Local knowledge (always start here)

Read these files in order of relevance to the question:

- `references/cowork-environment.md` — sandbox paths, bash↔file-tool mapping, file handling rules, package management, scheduled tasks, artifacts, computer-use tiers, deferred tool loading
- `references/claude-code.md` — Claude Code CLI, hooks, slash commands, settings, MCPs, Agent SDK, Anthropic API
- `references/model-behavior.md` — knowledge cutoff, formatting defaults, refusal patterns, common quirks
- `references/general-ai-best-practices.md` — prompting patterns, context window management, when to use subagents, evals
- `references/best-practices.md` — **living document, append-only.** Workarounds and gotchas accumulated from prior sessions. ALWAYS check this — it's the highest-signal file because it represents real lessons.

### 2. Session/log context

If the question is about something that happened recently in this or a previous session, use the session tools:

```
mcp__session_info__list_sessions
mcp__session_info__read_transcript
```

Useful for "why did Claude do X earlier" or "I think we set this up last week."

### 3. Web search (last resort, but don't hesitate when needed)

If the local references don't cover it — especially for recent product changes — use `WebSearch` and `mcp__workspace__web_fetch`. Prefer these domains:

- `docs.claude.com` — product docs (Claude Code, API, Agent SDK, MCP)
- `support.claude.com` — support articles, troubleshooting
- `anthropic.com/news` — announcements, policies
- `github.com/anthropics/*` — open-source repos (Claude Code, Agent SDK examples)

If web_fetch returns a page shell with no real content, the page is client-rendered — escalate to Claude-in-Chrome tools per the system prompt's guidance. Never fall back to `curl` / `wget` / `requests` — those are explicitly forbidden.

## The self-update protocol

When you discover something worth remembering — a workaround, a corrected mental model, a non-obvious gotcha — **append it to `references/best_practices.md` before ending the turn.** This is what makes the skill compound in value over time.

What qualifies as "worth remembering":

- A bash path that surprised you (e.g., outputs mounted at `/sessions/<id>/mnt/outputs/` not `/Users/...`)
- A tool that needs loading via `ToolSearch` before use, and the right keyword query
- A subtle behavior of a connector (Slack search returns N results but truncates threads, etc.)
- A pattern that worked unexpectedly well, or a pattern that wasted turns
- A user-confirmed correction to something you previously assumed

How to append (keep it disciplined so the file stays scannable):

```markdown
## YYYY-MM-DD — short title

**Context:** what triggered the lesson (one sentence)
**Lesson:** the takeaway, written so future-Claude can act on it without re-deriving
**Source:** session ID / user confirmation / docs URL, so it can be verified later
```

Do NOT append speculation. Only append things you verified worked, or that the user confirmed. A wrong entry in best_practices.md is worse than no entry.

If `references/best_practices.md` grows past ~300 lines, the skill should suggest a consolidation pass — group entries by topic, dedupe, archive stale ones to `references/best_practices_archive.md`.

## How to answer the user — keep it tight

This skill exists to make you *more useful*, not more verbose. Self-knowledge answers tend to balloon into mini-essays because the underlying mechanics feel interesting — resist that. The user wants the fix, not a tour of the sandbox.

**Lead with the answer or the action in the first sentence.** No framing preamble ("Ah, good question — let me explain what's happening here..."), no restatement of the user's problem back at them, no opening header. The first line should already be useful.

**For "what's the best way to..." style requests, put tweakable options up front.** If you're about to propose a setup with knobs the user might want to adjust (timezone, format, frequency, recipients), surface those *before* the implementation details — not buried at the end. The user is trying to decide, not approve.

**Default to short prose, not stacked headers.** Two or three short paragraphs usually beat four H2 sections. Only reach for headers when the response genuinely has 3+ distinct phases the user will scan between (e.g., a setup proposal with a clearly separable "what I'll do" / "what you should know first" / "go-ahead?"). For an explanation or diagnosis, prose is almost always right.

**Collapse meta-narration.** Phrases like "Here's what went wrong", "The rule I'm internalizing", "What I'll record" — pick one or fold them into a single closing sentence. The user doesn't need a play-by-play of your reasoning structure.

**When you update `best_practices.md`, mention it in one short line at the end** — not its own section. "Recording this so I don't trip on it next time." That's enough.

**Don't dump references.** Synthesize. The references exist so you don't have to guess, not so you can recite them. If you find yourself transcribing a reference file into the chat, stop and summarize.

A good rule of thumb: if your draft response is over ~200 words for anything other than a multi-step proposal, look for what to cut. The cuts are almost always: opening framing, repeated explanations, and meta-sections about what you learned.

## When you genuinely don't know

Say so plainly, offer your best guess clearly labeled as a guess, and propose the cheapest experiment (one bash probe, one test call). Once confirmed, record it per the self-update protocol — every "I don't know" should turn into a "now I know, and so will future-me." That's the whole point of the skill.

## Bundled resources

- `references/cowork-environment.md` — Cowork sandbox, paths, tools
- `references/claude-code.md` — Claude Code, Agent SDK, API
- `references/model-behavior.md` — model defaults and quirks
- `references/general-ai-best-practices.md` — prompting, context, evals
- `references/best_practices.md` — living workarounds log (append-only)
- `scripts/append_best_practice.py` — helper for clean appends to best_practices.md
