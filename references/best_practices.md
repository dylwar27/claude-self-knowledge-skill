# Best Practices — Living Log

This file is **append-only** during normal use. Entries are added when Claude discovers a workaround, gotcha, or lesson worth carrying forward. Only add entries that have been verified — speculation belongs nowhere near this file.

Format for each entry:

```
## YYYY-MM-DD — short title
**Context:** what triggered the lesson
**Lesson:** the actionable takeaway
**Source:** session ID / user / docs URL
```

When the file grows past ~300 lines, run a consolidation pass: group by topic, dedupe, move stale entries to `best_practices_archive.md`.

---

## 2026-05-26 — Skill seeded

**Context:** Self-knowledge skill created.
**Lesson:** Append entries here as workarounds are discovered. Each entry should let a future invocation act without re-deriving.
**Source:** Initial skill authoring session.

## 2026-05-26 — Don't refuse deferred tools; load them via ToolSearch

**Context:** User asked for a web search; Claude saw `WebSearch` listed in the system reminder but no usable schema, and incorrectly told the user the tool wasn't available.
**Lesson:** A tool name appearing in a `<system-reminder>` without a callable schema means **deferred**, not **unavailable**. Default action is to load it before refusing: `ToolSearch({ query: "select:WebSearch", max_results: 5 })` for one tool, or keyword/bulk like `{ query: "computer-use", max_results: 30 }` for whole toolkits. Only declare a capability missing after ToolSearch itself returns nothing.
**Source:** User correction, 2026-05-26 eval session.

## 2026-05-27 — Terminal is tier-click; hand user a one-liner instead of typing
**Context:** Needed to run git init + gh repo create on the user host to push a skill to GitHub.
**Lesson:** computer-use cannot type into Terminal (tier-click). For shell ops on the user host: paste a single chained command into the chat for the user to run themselves. Faster than the clipboard-paste-click GUI dance.
**Source:** 2026-05-26 skill creation session, user pushing self-knowledge skill to GitHub
