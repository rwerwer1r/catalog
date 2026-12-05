---
name: agent-evaluation
description: Use when measuring whether an agent instruction, Skill, or execution strategy improves task outcomes.
---

# Agent evaluation

## Relevance gate

Use for a decision about measured agent behavior. For static review or ordinary software testing, stop here. Do not incur unapproved cost or access private logs.

Freeze the baseline, candidate, tasks, outcome checks and decision threshold. Include an unrelated task if over-activation is a risk. Match prompts, inputs, model, runtime, tools and permissions except for the variable under test; isolate variants and prevent access to scoring hints or other runs.

Pilot cheaply; repeat only when stochastic variation could change the decision. Grade real artifacts with deterministic probes first; blind subjective comparisons where practical. Confirm actual Skill invocation, context reads and effects using permissible evidence. Do not infer compliance from self-report.

Compare success and regressions alongside available input/output and reasoning-token usage, routing reads, tool calls, latency and cost. Label missing metrics; length is a proxy, not measured inference cost. Test removing a clause or route when its cost matters and its value is uncertain.

Report observed scores, variation, leaks or failures, resource use and the decision supported. Do not claim independence or empirical benefit from a static check or an authored scenario.
