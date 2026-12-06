---
name: agent-asset-authoring
description: Use when creating, revising, auditing, or retiring reusable agent Skills, rules, roles, references, templates, or modules; not for application coding or installation.
---

# Agent asset authoring

## Relevance gate

**Use only for** creating, changing, reviewing, or retiring reusable agent assets. Not for general document editing, application development, or installation. If unrelated, **stop here**; do not load procedures or dependencies.

## Essential contract

Higher-priority instructions and authorization apply first; the target repository's scoped rules, layouts, and validation override this Skill's defaults. Never assume an account, branch, permissions, or source structure.

[Documentation authoring](../documentation-authoring/SKILL.md) is a **required one-way dependency** for asset documentation. Check that it is available; load and apply it **just before editing or reviewing written asset content**, reusing an unchanged loaded copy. If unavailable, report the blocker; do not claim complete authoring. It does not govern asset packaging and has no reverse dependency.

## Route

After acceptance, load only the matching procedure: [create or modify](references/author.md), or [audit, assess, deprecate, or retire](references/review.md). For mixed work, open the other only when its distinct steps are needed. If neither matches, stop. Reuse valid context.

**Output:** changed assets, dependency and compatibility impact, checks actually run, and unresolved limits. Neither publication nor structural checks prove downstream behavior.
