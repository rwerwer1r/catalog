---
name: software-research
description: Use when investigating how software works, why decisions were made, or whether technical alternatives fit a stated problem.
---

# Software research

## Relevance gate

Use for a bounded technical question or decision. For implementation or unrelated research, stop here. Research does not authorize edits, new dependencies, or production probes.

## Procedure

1. State the question, target revision, scope, and decision it supports. Identify evidence that would distinguish plausible answers.
2. Inspect relevant entrypoints, data flow, ownership, callers, and tests. Follow indirect contracts when they matter. For rationale, read dated decisions, commits, reviews, and issues; do not infer authors' intentions from code alone.
3. For external claims, prefer official specifications, maintained upstream source, and the relevant version. Distinguish supported contracts from implementation details. Confirm examples apply to the target.
4. Resolve consequential uncertainty with the smallest authorized safe probe or comparison. Compare observations with predictions. State inaccessible evidence and search scope; missing results do not establish absence by themselves.
5. Answer directly or recommend a bounded option, comparing only material alternatives, compatibility, and trade-offs. Stop when further evidence is unlikely to change the decision.

Return source locations or links and revisions, observed facts, inferences, open questions, and the next useful decision. Never invent sources, motives, or results.
