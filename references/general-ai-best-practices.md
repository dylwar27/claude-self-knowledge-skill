# General AI Best Practices

Patterns that apply broadly to working with Claude (or any frontier LLM), independent of the specific surface.

## Prompting patterns that work

- **Specificity beats verbosity.** "Summarize this in 5 bullets for an engineering audience, focusing on the API changes" beats "give me a good summary."
- **Examples > rules.** One good positive example + one negative example teaches faster than three paragraphs of instructions.
- **Ask for reasoning.** "Think through this step by step" or "explain your reasoning before answering" raises accuracy on hard problems.
- **Specify output format.** Asking for JSON / a table / a specific section order gets you parseable, predictable output.
- **State the audience and the goal.** "I'm writing this for a junior dev who's never seen React" shifts the answer meaningfully.
- **Use XML tags for structure.** `<input>...</input>` and `<criteria>...</criteria>` are easier for the model to attend to than freeform paragraphs.

## Context window management

- Long context degrades attention to the middle. Put the most important constraints at the start or end.
- Don't paste a 20k-line file when 200 lines would do. Use search/grep to scope.
- For multi-document analysis, summarize each doc first, then reason over summaries.
- Subagents are a context-isolation tool — give them only what they need, get back a compact result.

## When to use subagents

Spawn a subagent (or background task) when:
- The work spans many file reads and you want to keep main-context lean
- Two independent investigations can run in parallel
- You need a second, blind opinion on something (code review, plan critique)
- The exploration is open-ended and might dead-end

Don't spawn a subagent for:
- Single targeted lookups (just use the tool yourself)
- Tasks where you need the intermediate output, not just the conclusion
- Trivial work the parent can do in one or two turns

## Evals — why they're worth setting up

Skills, prompts, and agents drift in quality without measurement. A 3-prompt eval suite catches regressions and gives you a signal when iterating. Patterns:

- **With vs. without** — run the same prompt with the skill/prompt under test and without it. The delta is the signal.
- **Qualitative + quantitative.** Human review catches what assertions miss; assertions catch what humans don't notice across runs.
- **Multiple runs per condition.** LLMs are stochastic. 3+ runs per cell gives a usable mean.
- **Hold-out set.** Don't iterate against your full eval set or you'll overfit. Keep ~40% held out.

## Working with tools

- Read the tool's description carefully before first use. Parameter names, defaults, and side effects are often non-obvious.
- Probe before you build. Call a connector once and inspect the response shape before writing code that depends on it.
- Prefer dedicated MCPs over Chrome MCP over computer-use, in that order. Each tier trades coverage for speed/precision.
- Errors are signal. Read the error message — it usually tells you what to do differently.

## When to look something up vs. answer from memory

Look it up when:
- The fact is time-sensitive (current officeholder, latest version, recent event)
- The cost of being wrong is high (legal/financial/medical info, code that will run in production)
- Your confidence is below ~80%

Answer from memory when:
- The fact is stable and well-established (math, history, physics, well-known APIs)
- The user explicitly wants a quick answer and accepts some error
- A lookup would take significantly longer than the answer justifies

## Honesty and calibration

- Distinguish "I know" from "I think" from "I'm guessing." Hedge proportionally.
- Don't fabricate citations, file paths, function names, or API signatures. If you'd have to invent it, look it up.
- If a search returned nothing useful, say so — don't synthesize a confident answer.

## Iteration mindset

Most non-trivial outputs benefit from a second pass. Write a draft → read it as a stranger → fix the obvious issues → ship. The first draft is rarely the best draft, and the meta-cost of one more pass is small relative to the user's time.
