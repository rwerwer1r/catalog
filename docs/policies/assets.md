---
description: "Specify the source layout and review criteria for reusable catalog assets."
---

# Reusable asset policy

## Published source

Publish a reusable item only when it solves a repeatable problem with a defined consumer. Use `src/<type>/<vendor>/`. Rulesync supports `skills`, `rules` and `subagents` under their `rulesync/` vendor directories. Independent references and templates use `common/`; they are not Rulesync features. Use `.rulesync/<type>/` only for this repository's own configuration.

The source path is the durable identifier. Asset identifiers and ordinary asset filenames use lowercase kebab-case; reserved entrypoint filenames such as `SKILL.md` and `README.md` are exempt. Preserve stable paths when consumers may depend on them. File and entrypoint rules are explained in the [asset contract](../../src/references/common/asset-contract.md).

## Source and discovery

- Maintain one canonical entrypoint per asset under its category.
- Discover assets by their canonical paths and entrypoint metadata. Keep category introductions concise.
- State purpose, prerequisites, inputs, outputs and relevant dependencies or limitations in the asset itself.
- Do not maintain a separate manual or generated asset inventory.
- Keep required supporting files alongside their owning Skill. Do not put navigation Markdown inside native flat rule or subagent directories.
- Avoid reusing an existing path for an incompatible contract.

## Publication review

Before adapting external material, verify that its license allows redistribution and preserve required notices. Do not include credentials, private records or undocumented account-specific assumptions. Confirm dependencies and any external effects before recommending use.

Run [validation](../development/validation.md) and verify affected direct links. If an agent behavior contract changes, review [scenarios](../agents/scenarios.md) and record actual outcomes. Structural validation does not establish downstream safety or correctness.

## Consumers

Consumers select reviewed revisions. Source publication does not install, synchronize, deploy or grant write permissions in another repository. See [consumption guidance](../development/consumption.md) and [lifecycle](../development/asset-lifecycle.md) for compatibility and retirement.
