---
name: software-debugging
description: Use when diagnosing a software defect, investigating a runtime failure, or implementing an authorized root-cause fix.
---

# Software debugging

## Relevance gate

Use for an actual or suspected defect. For general architecture questions or feature work, stop here. Diagnose read-only unless fixes or side-effecting instrumentation are authorized.

## Procedure

1. Establish expected versus observed behavior, revision, environment, and a minimal reproduction on the relevant interface. Use available logs, traces, history, and actual state without exposing secrets.
2. Trace the failure backward to the first incorrect decision or state. Test plausible mechanisms with discriminating observations. Use an authorized isolated probe when inspection cannot settle the cause. If attempts repeatedly fail, test their shared assumption.
3. Distinguish legitimate failure states from impossible states produced upstream. Check similar paths only where the same mechanism can occur. Separate confirmed cause from hypothesis.
4. If authorized, fix the responsible contract. Where feasible, establish a focused regression check that fails for the reported reason before the fix. Use the nearest practical check when a new test is disproportionately expensive. Do not hide symptoms with broad catches, retries, defaults, or suppressed diagnostics.
5. Re-run the original reproduction under comparable conditions and check relevant regressions. If evidence remains unavailable, mark diagnosis or correction unverified.

Return reproduction, cause and evidence, correction if authorized, before/after observations, and residual risk.
