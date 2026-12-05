---
name: software-review
description: Use when reviewing a software diff, PR, release candidate, or technical design for concrete defects and avoidable complexity.
---

# Software review

## Relevance gate

Use for code-specific review. For status-only queries, unrelated artifact reviews or implementation, stop here. If a general review already frames this task, add only distinct engineering checks; do not repeat it. Review alone grants no edit, merge, or deployment authority.

Pin the base, candidate and intended behavior. Inspect the diff and follow affected consumers. Check indirect contracts (storage, wire formats, configuration, dependency versions and lifecycle) when relevant.

Identify the facts the change must rely on to be safe. Try to disprove them using source and reachable paths; run a small authorized reproducer when it can resolve uncertainty. Check relevant boundary and failure cases, security (permissions, input validation, secrets), data integrity, irreversible effects, compatibility (interfaces, defaults, migrations, rollback), needless layers, and tests that miss changed behavior. Check usage docs when the consumer contract changes.

Retain a finding only with a reachable failure or concrete violated constraint, impact and evidence. Separate unresolved risks from defects. Reject style-only churn and merge duplicate causes. Use independent review when required or materially useful; verify its claims and report if a required independent reviewer is unavailable. Do not mislabel self-review.

Report actionable findings with locations, triggers and a focused correction or check. State tested and untested scope. Zero findings is valid. Recheck affected evidence at a changed revision, not the entire review by default.
