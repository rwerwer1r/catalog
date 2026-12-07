---
description: "Define the catalog's purpose, source directory ownership, and repository boundaries."
---

# Repository policy

## Purpose

`rwerwer1r/catalog` maintains reusable components for other repositories: Rulesync skills, rules and subagents, independent references and templates. Documentation and checks support this source library. This repository is not an application, worklog, installer or controller of consumer repositories.

## Canonical structure

| Path | Responsibility |
| --- | --- |
| `.rulesync/<type>/` | Repository-local Rulesync sources; never exported |
| `rulesync.jsonc` | Local generation targets and features |
| `mise.toml` | Pinned development tools and tasks |
| `lefthook.yml` | Native staged-file Git hooks |
| `biome.jsonc` | Shared formatting and file exclusion policy |
| `AGENTS.md`, `.agents/skills/` | Tracked standard rule and Agent Skills projections |
| `src/skills/rulesync/` | Reusable Agent Skills packages |
| `src/rules/rulesync/` | Reusable Rulesync rules |
| `src/subagents/rulesync/` | Reusable Rulesync subagents |
| `src/references/common/` | Reusable knowledge and technical contracts |
| `src/templates/common/` | Document templates |
| `src/README.md` | Source discovery; native feature directories contain assets only |
| `docs/` | Repository policies, development and agent maintenance guidance |
| `scripts/`, `tests/scripts/` | Verification utilities and tests |
| `.github/workflows/` | Repository CI |

**Source paths and entrypoint metadata own discovery.** Use the actual directory listing and concise READMEs; do not maintain separate asset inventories. Keep canonical source under its owner; documentation should link to it rather than copy it.

## Content boundaries

- Keep assets reusable and independent of any single consumer's private work.
- Do not commit credentials, personal data, private workspace exports, provider-specific generated projections or transient records.
- Use the type/vendor layout and native formats. Add a vendor only with a validated format and real assets; an empty reserved subagent directory may use an empty `.gitkeep`, never an installable Markdown placeholder. Do not export repository-local instructions.
- Apply [asset policy](assets.md) for source entries, [documentation policy](documentation.md) for docs and [language policy](language.md) for English.
- Maintain affected direct links and tests whenever the source structure changes.

## Consumers and maintenance

Downstream repositories explicitly select their assets and revisions; there is no automatic installation or synchronization. No catalog change may silently mutate a consumer or another account. Review source diffs and run [validation](../development/validation.md) before reporting completion. Structural validity is not proof of agent behavior.
