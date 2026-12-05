---
name: software-performance
description: Use when diagnosing a measured software slowdown, comparing performance alternatives, or implementing a targeted optimization.
---

# Software performance

## Relevance gate

Use for a performance question with a concrete workload or suspected bottleneck. For general feature work or unmeasured cleanup, stop here. Obtain approval for costly or production experiments.

## Procedure

1. Define the user-relevant workload, metric, baseline revision, acceptance threshold, and correctness guard. Capture actual baseline behavior before changing code; report if the problem cannot be reproduced.
2. Use a profile, trace, or counters to identify the limiting mechanism. Confirm successful work occurred inside the timed interval. Check errors, warm-up, caching, workload size, concurrency, and environment differences.
3. Consider removing wasted work, avoiding repetition, improving access patterns, or scheduling before adding caches, parallelism, or lower-level complexity. Tie changes to measured causes and preserve correctness and resource limits.
4. If authorized, change one material factor at a time. Repeat comparable measurements, control run order, report sample count and variability, and separate instrumented diagnosis from timing. Check the representative end-to-end path; a local win may not matter.
5. Keep changes with supported benefit or an explicit trade-off. If noise obscures the effect, call it inconclusive. Stop when the goal is met or further experiments are not justified; do not change the metric to claim success.

Return workload, measured limiter, baseline and comparison, spread and errors, correctness checks, and uncertainty.
