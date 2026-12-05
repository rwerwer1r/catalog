---
name: software-design
description: Use when choosing or revising software architecture, domain models, interfaces, or module boundaries before implementation.
---

# Software design

## Relevance gate

Use when the shape of a change is undecided. For a known mechanical edit or implementation of an accepted design, stop here. Design is not implementation authorization.

## Procedure

1. Ground the design in the user outcome, actual callers, current architecture, data shapes, invariants, platform contracts, and compatibility limits. Separate requirements from accidents of the current implementation.
2. Describe intended usage first: interfaces, representative inputs and results, ownership, and failure semantics. Choose structures and transitions that prevent invalid combinations and redundant coordination.
3. Compare the simplest viable design with a material alternative only where uncertainty exists. Weigh reader effort, demonstrated extension needs, migration, and operational risk. Prefer existing standard mechanisms; do not add a layer merely to follow a pattern.
4. Where an experiment can resolve a choice, run an authorized isolated prototype or narrow probe. Keep it disposable; compare results on the relevant surface. Experimental code is not production architecture by default.
5. Define the chosen contract, module boundaries, migration constraints, and acceptance evidence. Identify product and irreversible decisions that require approval.

Return the design, rationale, material rejected alternatives, unresolved decisions, and verification plan. Keep sketches and documents proportional to the decision.
