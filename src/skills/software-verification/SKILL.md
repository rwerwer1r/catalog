---
name: software-verification
description: Use when designing or executing software tests, regression checks, runtime verification, or invariant checks for a concrete contract.
---

# Software verification

## Relevance gate

Use for a specific verification question. For general review, benchmarking as the primary goal, or unrelated evaluation, stop here. Verify only authorized artifacts and environments; never change product behavior to make a check pass.

## Procedure

1. Pin revision, intended behavior, environment, and claims. Choose checks that reach the affected interface and important state or external effects. Reuse existing tools.
2. Derive expected results from the contract, not the implementation. Exercise decision-relevant success, failure, and boundaries. When practical, demonstrate that a regression check fails against the original or deliberately broken behavior in an isolated fixture.
3. Prefer real integration at the appropriate boundary to mocks of the code being verified. Use safe test data, isolated state, and reliable cleanup. For visual equivalence, pin comparable inputs, environment, and baseline before edits.
4. For risky invariants, concurrency, or broad input spaces, consider generated cases or formal checks when they add evidence. Establish correspondence to actual code, bounds, assumptions, and check sensitivity. A model result covers only its stated scope.
5. Run meaningful checks; confirm the work and effects occurred. Distinguish product defects from invalid or stale verification. Never relax assertions or baselines to hide failure.

Return revision, method, expected and observed results, reproducible evidence, and pass, fail, inconclusive, or not-run status per claim.
