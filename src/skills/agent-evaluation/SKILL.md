---
name: agent-evaluation
description: Use when assessing whether an agent Skill, prompt, instruction set, or execution strategy improves real task outcomes.
---

# Agent evaluation

## Relevance gate

Use for an empirical agent-behavior question. For static asset review, ordinary software tests, or unrelated work, stop here. Do not install assets, spend resources, or read private transcripts without authorization.

## Procedure

1. Define the decision, baseline, candidate, representative tasks, failure cases, and acceptance criteria before running. Prefer observable artifacts and deterministic probes. Include a negative-control task if unwanted activation or context cost matters.
2. Match fixtures, instructions, tools, model or runtime, and permissions except for the intended variable. Isolate runs and prevent access to other candidates, answers, or hidden scoring information.
3. Run a cheap pilot. If resources permit and variability matters, repeat trials. Measure task success, regressions, context and tool cost, and safety; longer output is not evidence of better work.
4. Score artifacts against declared criteria. Use blinded comparison and independent assessment for judgment-sensitive cases when genuinely available. Verify actual invocation, context use, and effects from permissible evidence rather than self-report.
5. Report observations, spread, failures, contamination, missing checks, and the supported decision. Compare a minimal candidate with the baseline when instructions may be redundant. Recommend changes only when benefit justifies their cost.

Do not claim empirical success from authored scenarios, static validators, or hypothetical agents.
