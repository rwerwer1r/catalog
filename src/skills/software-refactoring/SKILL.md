---
name: software-refactoring
description: Use when restructuring software to reduce complexity while preserving its agreed observable behavior.
---

# Software refactoring

## Relevance gate

Use for a structural change with a behavior-preserving contract. For new behavior, an unresolved defect, or unrelated cleanup, stop here. Confirm scope and compatibility requirements.

## Procedure

1. Identify observable behavior and real consumers, including indirect uses through configuration, serialization, plugins, or generated code. Record existing failures separately. Establish pre-change characterization or comparison before restructuring.
2. Name the concrete structural problem and target shape: duplicated decisions, confused ownership, needless layers, or coupled state. Favor a design that reduces reader effort without moving complexity elsewhere.
3. Remove proven dead or redundant paths when safe. Preserve intentional boundaries, diagnostics, and non-obvious constraints. Add abstractions only when they remove real duplication or clarify a contract. Do not disguise a behavior fix as equivalent restructuring.
4. Move coherent slices. Migrate affected callers and tests together; retire old interfaces only after checking consumers and authority. Honor external compatibility, migration windows, and rollback.
5. Re-run the pinned checks and inspect the call graph and diff. For significant reshapes, compare before/after behavior on the actual interface. If ownership, reasoning, or maintenance does not improve materially, preserve the original.

Return structural improvement, behavior evidence, compatibility effects, and unverified cases. Fewer lines or a clean build does not establish equivalence.
