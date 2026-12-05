---
name: development-principles
description: Use when designing, implementing, debugging, refactoring, or reviewing software changes to prevent AI-generated complexity and unverified behavior.
---

# Development principles

## Relevance gate

Use for software engineering decisions. For unrelated work, stop here. Respect local contracts, conventions, and approval boundaries. Start from actual requirements and existing code.

## Principles

- **Solve the real problem.** Trace behavior and ownership. Reproduce defects when feasible; repair the responsible invariant rather than mask symptoms with retries, defaults, or swallowed exceptions. If fixes keep failing, test the underlying assumption.
- **Design the model first.** Make domain rules, state transitions, and ownership explicit. Use types and established boundaries to prevent invalid states rather than scattered defensive branches. Handle legitimate failure states; preserve security and compatibility contracts.
- **Keep the change necessary.** Reuse standard mechanisms. Remove proven obsolete paths before adding layers when authorized. Justify abstractions, dependencies, configuration, and shims by present requirements. Favor a cohesive solution over a merely small diff; do not redesign unrelated code.
- **Make code easy to follow.** Keep related behavior together; minimize indirection and mutable scope. Use domain names. Comments should explain non-obvious intent or constraints, not repeat code.
- **Prove the outcome.** Verify the affected observable behavior with relevant tests or reproduction. Do not weaken assertions to obtain a pass or confuse a successful build with behavioral proof.

Apply only principles that change a decision, not a mandatory checklist. Use existing workflows for planning and review. Report consequential decisions, actual checks and remaining uncertainty. Stop when acceptance is supported and further changes have no material benefit.
