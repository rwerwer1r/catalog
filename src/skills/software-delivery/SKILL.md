---
name: software-delivery
description: Use when preparing a software pull request, checking merge readiness, or delivering an approved release or handoff.
---

# Software delivery

## Relevance gate

Use for a concrete delivery task or status check. For coding, investigation, or unrelated maintenance, stop here. Preparing or reviewing a change does not authorize merge, force-push, deployment, or release.

## Procedure

1. Confirm owner, destination, base, head, intended outcome, working state, and authority. Reconcile existing PRs and dependencies; keep unrelated work out.
2. Inspect the real diff and consumer impact. Organize reviewable changes in meaningful order. Update relevant usage, migration, rollback, and verification information without duplicating canonical documents. Keep unresolved work a draft or identify the gap.
3. Report checks and findings against the exact revision. Reconcile comments by evidence; address only authorized material defects. Distinguish a broken check, flake, blocked environment, and behavior failure. Do not disable gates or rerun blindly.
4. Recheck live base/head, approvals, conflicts, required CI, and relevant verification before consequential actions. Changed patches or environments invalidate affected evidence; repeat only checks no longer supported. Preserve independent sign-off requirements.
5. Execute only the approved delivery action when gates hold. Confirm remote state. Otherwise report ready, blocked, or needs review with the next action.

Return goal, scope, consequential choices, impact, verified revision and checks, unresolved risk, and actual delivery status. Preserve a usable resume point when interrupted.
