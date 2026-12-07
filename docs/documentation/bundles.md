---
description: "Guidance for coherent multi-page documentation bundles with concise entrypoints and direct links."
---

# Bundle documents

## When to bundle

Use a bundle when a topic requires several closely related pages with shared prerequisites, ownership or lifecycle. Do not create one for a single short procedure or merely to mirror existing canonical content.

## Layout

Each bundle has a concise `README.md` stating its goal, audience, and necessary direct links. Use the actual directory to discover other members; describe prerequisites or reading order only when useful. Each member should be understandable independently and follow [frontmatter rules](frontmatter.md).

## Ownership and reuse

Give the bundle one canonical home. Reusable Skills, modules and references belong under `src/` and are discovered at their canonical source paths; bundles may link to them but must not copy authoritative source. A bundle cannot change repository permissions or automatically install assets.

## Review

Check that needed entrypoints and relative links exist, prerequisites are explicit and instructions do not contradict repository policy. Run the [documentation checks](../development/validation.md) and report any untested behavior as not run.
