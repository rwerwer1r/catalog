---
name: development-principles
description: Use when engineering trade-offs require judgment about design, complexity, failure, or proof.
---

# Development principles

## Relevance gate

Use for requested principles or consequential engineering judgment. If routine work or the active workflow already settles the decision, stop here. Follow local contracts and authority.

## Principles

- Optimize the user's actual outcome, including maintainers and API consumers, not feature count or diff size.
- Model before adding logic. Give facts and mutable state a single owner; choose types and transitions that exclude invalid states. Validate untrusted inputs at boundaries. Isolate concurrent writers; reconcile live state before retrying partial operations.
- Find the first broken invariant. Test the shared premise of repeated failed fixes. Handle legitimate errors; do not silence symptoms.
- Subtract before expanding. Prefer native mechanisms and the design that would naturally accommodate the requirement from the start. Keep simple code simple; require a present reason for layers, dependencies and compatibility shims.
- Reduce the reader's path and hidden state. Preserve comments explaining real constraints. Enforce recurring mechanical mistakes in structure, types or checks before adding instructions.
- Prove the intended effect. Use a checkable outcome and the cheapest discriminating evidence. For costly repeated work, prefer a small rerunnable tool over manual repetition. Keep changes only when they help.

Apply only decision-changing principles. Proceed on authorized reversible choices; reserve consequential product or irreversible decisions for approval.
