---
name: development-principles
description: Use when making software engineering decisions to prevent unnecessary complexity, shallow fixes, and unverified outcomes.
---

# Development principles

## Relevance gate

Use for engineering judgment during software work. For unrelated work, stop here. Local contracts and explicit authority take precedence.

## Principles

- **Start with the outcome.** Identify the user or caller need and what observation establishes success. Favor a complete useful path over speculative features.
- **Own each invariant once.** Shape data, types, transitions, and boundaries around the domain. Validate at trust boundaries; avoid redundant internal guards where invariants hold. Separate mutable ownership before adding coordination. Make retryable operations safe to repeat when needed.
- **Fix the origin.** Find where behavior first diverges from its contract. Test assumptions that repeatedly fail. Handle legitimate failures; do not conceal defects with permissive defaults, swallowed errors, or unmotivated retries.
- **Keep the design necessary.** Reuse native facilities and established abstractions. Remove proven obsolete paths when permitted. Justify new layers, dependencies, options, and shims by current requirements. Do not trade a worse architecture for a smaller diff.
- **Reduce reader effort.** Keep related behavior together, limit indirection and mutation, and derive redundant facts rather than synchronize them. Preserve comments explaining constraints or intent. Prefer enforceable invariants to repeated advice.
- **Verify the outcome.** Sequence changes around observable checks; derive expected results independently. Keep changes with supported benefit. Builds and confident reports alone are not behavioral evidence.

Apply only principles that change a decision. Avoid ritual or unrelated cleanup. Report consequential choices, actual evidence, and unknowns.
