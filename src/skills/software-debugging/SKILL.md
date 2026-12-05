---
name: software-debugging
description: Use when locating a software failure mechanism or fixing an authorized defect.
---

# Software debugging

## Relevance gate

Use for actual or suspected incorrect behavior. For a general code explanation or feature, stop here. Diagnosis alone permits no product edits; use only authorized probes.

Pin the intended and observed result, revision and environment. Reproduce on the affected interface when possible. If not, reduce the trigger or inspect existing traces; state what cannot be observed.

Split plausible causes with observations that would distinguish them. Trace the bad state back to its first producer; instrument narrowly when necessary and authorized. After repeated failed fixes, test the assumption they share before proposing another. Separate valid failure states from states the program should never create.

If authorized, correct the responsible behavior, not just the symptom. Prefer a cheap regression test that fails for the right reason before the fix; otherwise use the closest credible check. Remove disproven workarounds and temporary instrumentation; retain useful diagnostics where justified.

Repeat the original reproduction under comparable conditions, check affected regressions and report the mechanism, evidence and remaining uncertainty. If the original failure could not be reproduced or the correction was not tested, label the remaining proof gap.
