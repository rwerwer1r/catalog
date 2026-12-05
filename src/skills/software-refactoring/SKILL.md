---
name: software-refactoring
description: Use when changing software structure while preserving the agreed observable contract.
---

# Software refactoring

## Relevance gate

Use for authorized structural improvement. For new behavior or defect repair, stop here; separate those changes if discovered.

Pin the observable contract (results, errors, side effects) and affected consumers. Use an existing sufficient check or capture a pre-change characterization before moving code. Distinguish known defects from intentional behavior.

Name what the new structure removes: repeated decisions, unclear ownership, avoidable indirection or coupled state. Subtract proven dead paths first. Keep useful boundaries and constraint comments; require an actual structural gain from any added abstraction.

Move coherent slices with their checks. Find callers through real interfaces, configuration and serialized data where applicable. Migrate internal callers and retire the old path together when safe; preserve required external compatibility and rollout constraints.

Compare the relevant before/after behavior, inspect the resulting structure and reject a reshape that merely relocates complexity. Report the simplification, equivalence evidence and any unverified behavior. Defer risky restructuring when the preservation claim cannot be checked. Lint, type checks and fewer lines alone do not prove equivalence.
