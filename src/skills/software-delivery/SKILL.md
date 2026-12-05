---
name: software-delivery
description: Use when preparing a PR, checking merge readiness, or carrying out a specifically approved software release.
---

# Software delivery

## Relevance gate

Use for delivery of a defined software change. For status alone, read the relevant live state once and stop here; for unrelated work, stop here. Preparing or reviewing a change is not approval to merge, force-push, deploy or release.

Verify the target account, branch, base, head and existing PR. Inspect the actual diff; group reviewable changes in meaningful order without rewriting history unless approved. Explain goal, scope, material trade-offs, consumer effects and current verification. Include migration or rollback only when relevant; keep unfinished work a draft.

Adjudicate review comments against evidence. Distinguish product defects, broken checks, flakes and environment blockers; do not rerun blindly, loosen gates or turn review into unrelated work.

Before a permitted delivery action, recheck live base/head, dependencies, conflicts, approvals and required checks. Repeat evidence invalidated by new code or environment only. Honor required independent sign-off. Execute only the authorized action, then verify remote state.

Return the link, exact tested revision, actual checks and remaining blocker or next action. If interrupted, preserve the minimal state needed to resume.
