---
name: software-performance
description: Use when a software workload needs a performance diagnosis, comparison, or targeted optimization.
---

# Software performance

## Relevance gate

Use for a concrete performance question. For unmeasured cleanup or ordinary feature work, stop here. Obtain approval for costly or production experiments.

Choose a representative workload, metric, decision threshold and correctness check. Measure a baseline; confirm work actually completes and count errors or omitted effects. Check cache, warm-up, concurrency and other environment differences.

Use a profile, trace or counters to identify the real limiter; do not optimize a suspected hot path on source inspection alone. Check whether the claimed gain is plausible given the cost of the changed work. Prefer removing unnecessary work, avoiding repetition and better data access before introducing complexity.

Change one material factor at a time if authorized. Compare equivalent runs, control order and repeat when variation could change the decision. Keep instrumented diagnosis separate from timing. Verify the user-relevant path and resource trade-offs, not only a microbenchmark.

Report baseline, result, work/error counts, limiter, sample count and variability, plus correctness. Label ballparks or noisy differences as such. Keep only justified gains; stop when the target is met or further trials are not worthwhile.
