---
name: software-planning
description: Use when preparing a requested software plan or sequencing risky or dependent implementation work.
---

# Software planning

## Relevance gate

Use for a requested plan or material sequencing risk. For a routine edit without a requested plan, stop here. Planning grants no execution authority.

Reuse the chosen outcome and design; resolve only uncertainties that could invalidate the sequence. List blocking prerequisites and order work so costly unknowns become observable early.

Each material unit has a bounded change, expected effect and check. Capture a baseline before moving behavior. Keep units independently verifiable where practical; an authorized migration may use explicit reversible checkpoints rather than accumulating temporary shims.

Parallelize only when the outputs can be owned independently and the gain exceeds coordination cost. Keep tightly coupled work with one owner. Include compatibility, rollout and rollback gates only where they matter.

Return the shortest usable sequence, dependencies, acceptance and decisions still needed. A one-step plan may be one sentence. Persist it only when coordination or safe resumption needs it; stop if execution was not requested.
