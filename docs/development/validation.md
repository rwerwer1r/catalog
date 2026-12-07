---
description: "Explain catalog checks, evidence requirements, and limits of automated verification."
---

# Validation and tests

## Available checks

From the repository root with Python 3.11+:

```sh
python3 scripts/validate_catalog.py
python3 scripts/validate_docs.py
python3 -m unittest discover -s tests/scripts -v
```

The PR template's validation commands must match the executable CI checks; a unit test guards against drift. The source validator checks local and reusable Rulesync source boundaries, type/vendor paths, subagent metadata, naming, entrypoint headings, required Skill frontmatter, direct Skill procedure links, local Markdown links, and absence of standalone indexes in source. Extra Markdown procedures at the Skill root are rejected. The documentation validator checks supported frontmatter syntax, single H1, local Markdown targets, directory README presence, and absence of standalone indexes. Unit tests guard direct on-demand routes and lightweight Skill entrypoints with **character-count proxies**, not measured tokens, latency, or behavioral compliance. [CI](../../.github/workflows/validate.yml) runs the same commands.

## Development tasks

Run from the repository root with mise installed:

| Task | Action |
| --- | --- |
| `mise run setup` | Install the pinned tools, generate agent assets, and install Git hooks |
| `mise run update` | Upgrade project tool versions and update their pins; review the diff and align the Rulesync schema URL if its version changes |
| `mise run sync` | Regenerate local Rulesync assets |
| `mise run format` | Apply Biome formatting and safe lint fixes to authored JSON/JSONC |
| `mise run check` | Check mise, Git, Python 3.11+, the pinned tools, and Lefthook configuration and installation |

`setup` relies on mise's native automatic tool installation. Run `mise run --skip-tools check` to diagnose the existing environment without task-triggered tool installation. The check fails if required tools or hooks are missing; run `setup` to prepare them. Use `mise doctor` separately for shell activation diagnostics. Lefthook applies Biome's safe fixes to staged JSON/JSONC files only and restages them. Both paths use `biome.jsonc`: inherit Git ignores, force-ignore generated agent assets (including tracked standard skills), curated installs, lockfiles, cache, temporary and system paths, and reuse `.editorconfig`. Commits containing only excluded files must not fail. Full validation remains in CI; hooks do not run upgrades or Rulesync generation. There are no declared external Rulesync sources or Bun package dependencies to install or update.

## Rulesync generation

Run `mise run setup`, `mise run format`, and `mise run sync` as needed. Check `git diff --exit-code -- AGENTS.md .agents/skills/` and `git status --porcelain` for projection drift. CI uses the same pinned tools in `mise.toml`, runs the shared `check` task after `setup`, and exercises the installed pre-commit hook in an isolated Git repository. Tool upgrades are not performed automatically by CI. CI rebuilds standard projections from clean inputs in a disposable checkout to detect stale, missing or changed generated files. The smoke test installs the reusable assets from the checked-out revision through native Rulesync Git transport into a temporary consumer, verifies the lockfile with `install --frozen`, and checks generation, supporting files, and Git tracking boundaries. The published TJ subagents verify native installation and generation for Codex CLI, Copilot, and Antigravity. These checks do not establish runtime permission or behavior enforcement. No production consumer repository is modified.

## Manual and behavioral review

The documentation validator does not check external URLs, heading anchors, full Markdown/YAML parsing or the truth of claims. Review [documentation quality](../documentation/review.md) and run representative [agent scenarios](../agents/scenarios.md) when instructions change behavior.

Scenario execution is **not automated in the current CI**. Integration tests are consumer-specific and require explicit access. Record actual results using [verification evidence](../agents/verification.md) and avoid implying that missing checks passed.

## Decision rules

- Documentation-only change: check canonical ownership, frontmatter, internal links and language.
- Asset source or navigation change: run packaging validation and unit tests.
- Behavior-affecting asset change: review scenario coverage and execute applicable controlled cases or state what is unverified.
- Breaking interface, installation or permission change: assess consumers, approval and rollback.

Report passed, failed, not run and not applicable separately; a green CI job proves only its configured steps.
