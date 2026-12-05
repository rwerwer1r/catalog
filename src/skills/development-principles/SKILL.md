---
name: development-principles
description: Use when engineering trade-offs require judgment about design, complexity, failure, or proof.
---

# Development principles

## Relevance gate

Use for requested principles or consequential engineering judgment. For routine work with no open judgment call, stop here unless explicitly requested. Follow local contracts and authority.

## Principles

- Optimize the user's actual outcome, including maintainers and API consumers, not feature count or diff size.
- Model before adding logic. Give facts and mutable state a single owner; choose types and transitions that exclude invalid states. Validate untrusted inputs at boundaries. Isolate concurrent writers; reconcile live state before retrying partial operations.
- Find the first broken invariant. Test the shared premise of repeated failed fixes. Handle legitimate errors; do not silence symptoms.
- Subtract before expanding. Prefer native mechanisms and the design that would naturally accommodate the requirement from the start. Keep simple code simple; require a present reason for layers, dependencies and compatibility shims.
- Reduce the reader's path and hidden state. Preserve comments explaining real constraints. Enforce recurring mechanical mistakes in structure, types or checks before adding instructions.
- Prove the intended effect. Use a checkable outcome and the cheapest discriminating evidence. Use a small rerunnable tool when it reduces the cost or risk of nontrivial work. Keep changes only when they help.

Minimize the combined cost of routing, context and reasoning to reach a verified outcome. Reuse evidence; load more or delegate only for a decision-changing gap. Apply only relevant principles. Proceed on authorized reversible choices; reserve consequential product or irreversible decisions for approval.
