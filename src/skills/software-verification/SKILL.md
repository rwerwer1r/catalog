---
name: software-verification
description: Use when a software behavior, regression, test, or invariant needs evidence beyond a general review.
---

# Software verification

## Relevance gate

Use for a requested test or a software proof that needs its own procedure. For a routine check already covered by the active workflow, performance measurement, or agent evaluation, stop here. Never alter requirements to obtain a pass.

Pin the artifact and relevant environment. Test the contract through the nearest meaningful interface; derive expected results independently and inspect important effects, not just exit codes. A good behavioral test fails when behavior breaks and survives an internal rewrite. Show sensitivity on the original defect or a safe broken variant where practical.

Reuse local test facilities. Use real components at the boundary under test and mocks only where an external dependency warrants isolation. Use safe state and cleanup. For visual parity, compare pinned baselines under equivalent conditions.

Use generated inputs or formal checks only for important invariants that ordinary examples cannot settle. Check that the model matches the code; state bounds, assumptions and counterexamples. If a repeated proof gap needs a small reproducible harness, validate it before relying on it.

Report actual outcomes per claim: pass, fail, inconclusive or not run, with reproducible evidence. Distinguish bad tests, unavailable prerequisites and product defects. Do not weaken assertions, models or baselines to hide failures.
