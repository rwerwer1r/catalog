---
name: software-design
description: Use when selecting a software architecture, interface, state model, or module boundary that is not already settled.
---

# Software design

## Relevance gate

Use for requested design or unresolved structural choices. For mechanical edits or an accepted shape, stop here. Design does not authorize production edits.

Start with the user or caller experience, real access patterns and constraints. Sketch how a caller uses the proposed interface, including result and failure semantics, before implementing it. Name data ownership and invariants; select types, structures and boundaries that remove invalid states instead of adding guards.

For an unfamiliar or consequential shape, compare the simplest viable alternatives as if the new requirement were known from the start. Count added indirection, shared state, compatibility cost and real consumer needs. Do not redesign unrelated code.

If a cheap experiment can decide the choice, test competing shapes in isolation with the same relevant workload or interaction; treat the prototype as evidence, not production code. Reuse it only after separate production acceptance. Skip experiments when the answer is already supported.

Return the chosen contract, material trade-off, acceptance check and migration implications. Leave unresolved product preferences and irreversible choices to the authorized decision maker.
