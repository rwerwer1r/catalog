---
name: software-implementation
description: Use when implementing an authorized new or changed software feature; not for defect repair or behavior-preserving refactors.
---

# Software implementation

## Relevance gate

Use for authorized feature behavior. For investigation, review-only work, defect repair or structural-only changes, stop here. Follow the target contracts.

Trace the existing user path and pin its intended new result and preserved behavior. Settle material interface and ownership choices before coding.

Build the smallest complete path through real callers and the existing platform. Keep data authoritative in one place; avoid unused extension points, placeholder success, duplicated fallbacks and unrelated cleanup. For repeated mechanical edits, validate a small deterministic transformation before applying it more widely.

Use the nearest meaningful check; honor test-first requirements and capture a useful pre-change result when feasible. Deliver checkable slices, verifying changed behavior rather than merely compiling. Update actual consumers, configuration and docs when their contracts change; retire only proven obsolete paths within authority.

Inspect the final diff and exercise the requested outcome, important failure cases and effects. Discard speculative edits from this task that fail to support the outcome. Report the actual results and gaps, not an implementation inventory or a completion claim based on mocks.
