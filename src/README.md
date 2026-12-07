# Reusable source

Use `src/<type>/<vendor>/` for canonical reusable assets. Discover packages by directory and entrypoint metadata.

- Rulesync: [skills](skills/rulesync/), [rules](rules/rulesync/), [subagents](subagents/rulesync/).
- Vendor-neutral (`common`): [references](references/common/), [templates](templates/common/).

`rulesync` names the source format; `common` identifies assets without a vendor format. Add other vendors only when real assets require a supported format. The subagent directory is ready for publication; it contains no published role yet.

Repository-local Rulesync source remains in `.rulesync/`. See [consumption](../docs/development/consumption.md).
