---
name: software-review
description: Use when reviewing a software diff, pull request, design change, or completed implementation for defects and unnecessary complexity.
---

# Software review

## Relevance gate

Use for a bounded software change review, including self-review. For implementation, unrelated artifact review, or a status-only request, stop here. Review does not authorize fixes or merge.

## Procedure

1. Pin base and candidate, intended behavior, changed paths, and contracts. Inspect the real diff.
2. Follow changes to actual callers and consumers. Look beyond symbols when contracts cross storage, serialization, configuration, concurrency, dependency versions, or lifecycle boundaries. Prioritize plausible correctness, security, data, compatibility, and verification failures.
3. Identify assumptions on which safety depends. Attempt a focused disproof through source, a reachable counterexample, or authorized execution. Look for redundant ownership, needless abstraction, misleading comments, symptom guards, and insensitive tests. Retain structural findings only when they have concrete consequences.
4. Challenge each candidate: is the trigger reachable, is a contract violated, and would the correction help? Combine common causes. Separate defects, evidence-backed risks, and untested questions. Zero actionable findings is a valid result.
5. If independent review is needed and available, give reviewers the same scoped artifact and check their claims. Never call successive author passes independent. Revalidate evidence invalidated by a later change.

Return findings with location, trigger, impact, evidence, and correction or check. State reviewed scope and unrun checks. Do not invent issues or demand stylistic churn.
