---
name: software-planning
description: Use when a nontrivial software change needs a reviewable implementation plan, migration sequence, or coordinated work breakdown.
---

# Software planning

## Relevance gate

Use when sequencing, dependencies, or risk make planning useful. For obvious one-step edits, unrelated planning, or execution of an accepted plan, stop here. A plan grants no write or merge authority.

## Procedure

1. Pin outcome, source, constraints, acceptance evidence, and open design choices. Resolve only unknowns that could invalidate the plan; use a safe authorized experiment where cheaper than speculation.
2. Identify minimum work to reach the target state. Separate behavior changes, structural migration, and optional cleanup when their acceptance differs. Identify blocking prerequisites and dependencies.
3. Order checkable units. Establish baselines, regression checks, or migration guards before risky edits. Each unit names scope, expected artifact, contract to preserve or change, check, and response to failure.
4. Parallelize only genuinely independent outputs. Give writers separate ownership; use actual coordination for unavoidable shared mutation. Prefer one owner for tightly coupled work.
5. Account for compatibility, rollout, rollback, destructive operations, and approvals where relevant. Do not invent transitional APIs or artifacts to make a plan look complete.

Return a concise sequence with dependencies and acceptance criteria. Persist it only when needed for coordination, review, or resumption. Stop at the plan unless implementation was authorized.
