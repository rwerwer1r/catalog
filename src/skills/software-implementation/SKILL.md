---
name: software-implementation
description: Use when adding or changing a software feature with an established goal and authorized implementation scope.
---

# Software implementation

## Relevance gate

Use for authorized implementation of intended behavior. For investigation, review-only work, an isolated defect, or behavior-preserving restructuring, stop here. Confirm local instructions, permissions, and revision.

## Procedure

1. Trace the affected user or caller path. State acceptance and surrounding behavior to preserve. Resolve consequential interface and state-ownership questions before writing logic.
2. Choose the smallest complete path from public input to observable result. Reuse established facilities. Keep one authoritative representation; avoid placeholders, speculative extension points, duplicated fallbacks, and unjustified dependencies.
3. Identify meaningful verification. Follow local test-first requirements. Where a focused executable assertion is feasible, establish its pre-change result; otherwise record the baseline and limits without constructing a needless test system.
4. Implement coherent, checkable increments. Update real callers, schemas, configuration, and docs only where their contracts change. Remove superseded internal paths only after confirming consumers and authority; preserve external compatibility.
5. Exercise the intended interface, relevant failures, and effects. Inspect the real diff for scope expansion. Discard speculative edits that do not help acceptance.

Return consumer impact, material decisions, checks and actual results, and remaining limits. Compilation, mock success, or partial wiring alone does not prove a completed feature.
