---
description: "Locate this catalog's reader entrypoints and direct navigation paths."
---

# Catalog entrypoints

Apply the reusable [entrypoint authoring](../../src/skills/rulesync/documentation-authoring/references/entrypoints.md) procedure and [local frontmatter](frontmatter.md). Catalog discovery uses existing directories and entrypoints, not separate index files.

| Scope | Entrypoint |
| --- | --- |
| Repository | `README.md` |
| Source and category | `src/README.md`, actual type/vendor directories, independent category READMEs |
| Documentation area | `docs/<area>/README.md` |
| Skill | `src/skills/rulesync/<name>/SKILL.md` |
| Skill procedure | Direct link from the Skill to `references/<procedure>.md` |

Known targets can be opened directly. For unknown targets, inspect the nearest directory and relevant metadata. Run [validation](../development/validation.md) after changes.
