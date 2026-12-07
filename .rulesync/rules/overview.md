---
root: true
targets: ["*"]
description: "Catalog repository instructions"
globs: ["**/*"]
---

# Catalog agent instructions

This is `rwerwer1r/catalog`, a maintained source library for reusable assets. Confirm the intended account, branch and task before editing.

## Discover source and rules

1. Read [repository policy](docs/policies/repository.md) and the relevant [policies](docs/policies/README.md).
2. For source changes, read [asset policy](docs/policies/assets.md) and the affected asset. Discover from the actual `src/rulesync/<type>/` or other `src/` asset directory and asset entrypoint metadata; skip rediscovery if the target path is already known.
3. For documentation changes, follow [documentation policy](docs/policies/documentation.md) and the relevant [authoring guide](docs/documentation/README.md). For README.md, SKILL.md, or navigation work, use the owning [documentation-authoring Skill](src/rulesync/skills/documentation-authoring/SKILL.md) and its task route.
4. For agent work, use [operating model](docs/agents/operating-model.md) and [document-first harness](docs/agents/harness.md).
5. Follow [English language policy](docs/policies/language.md) for all committed content.

When the target is unknown, use the nearest directory and entrypoint metadata. When known, go directly to it after applicable rules. Do not maintain separate inventories or routing indexes.

## Rulesync

Edit `.rulesync/` for this repository's agent configuration; `src/rulesync/` is the reusable export, not an input to local generation. Track only the standard generated projections (`AGENTS.md` and `.agents/skills/`); ignore provider-specific outputs. See [consumption and generation](docs/development/consumption.md).

## Verify

- Keep edits scoped and repair affected direct links.
- Do not publish secrets, private project records or material lacking reuse rights.
- Run `python3 scripts/validate_catalog.py`, `python3 scripts/validate_docs.py` and `python3 -m unittest discover -s tests/scripts -v` when available.
- Report actual outcomes and unverified behavior; passing structural checks does not prove consumer behavior.
