"""Validate source structure and direct Skill routes without external dependencies."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

KINDS = ("references", "templates")
RULESYNC_KINDS = ("skills", "rules", "subagents")
NAME = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")



SKILL_FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
MD_LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)")


def _without_fences(content: str) -> str:
    lines = []
    fence = None
    for line in content.splitlines():
        marker = re.match(r"^\s{0,3}((?:\x60){3,}|~{3,})", line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            lines.append("")
        else:
            lines.append("" if fence else line)
    return "\n".join(lines)


def _link_targets(content: str):
    for match in MD_LINK.finditer(_without_fences(content)):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        yield target.split(' "')[0].split(" '")[0]


def _skill_frontmatter_errors(entry: Path, root: Path, content: str) -> list[str]:
    relative = entry.relative_to(root)
    match = SKILL_FRONTMATTER.match(content)
    if not match:
        return [f"{relative}: missing Agent Skills YAML frontmatter"]
    values = {}
    errors = []
    for line in match.group(1).splitlines():
        field = re.fullmatch(r"([a-z][a-z-]*):\s*(.*)", line)
        if field:
            key, value = field.groups()
            if key in values:
                errors.append(f"{relative}: duplicate frontmatter key: {key}")
            values[key] = value.strip().strip("\"'")
    name = values.get("name", "")
    description = values.get("description", "")
    if not NAME.fullmatch(name) or len(name) > 64 or name != entry.parent.name:
        errors.append(f"{relative}: invalid or mismatched Skill name")
    if not 1 <= len(description) <= 1024 or description in {"|", ">", "|-", ">-"}:
        errors.append(f"{relative}: missing or invalid Skill description")
    if not content[match.end():].lstrip().startswith("# "):
        errors.append(f"{relative}: Markdown body must begin with an H1")
    return errors


def _has_exact_entry(path: Path) -> bool:
    return path.parent.is_dir() and any(item.name == path.name for item in path.parent.iterdir())


def _skill_errors(skill: Path, root: Path) -> list[str]:
    entry = skill / "SKILL.md"
    if not entry.is_file() or entry.is_symlink():
        return []  # the source layout validator reports missing entrypoints
    errors = []
    body = entry.read_text(encoding="utf-8")
    errors.extend(_skill_frontmatter_errors(entry, root, body))

    for extra in skill.iterdir():
        if extra.is_file() and extra.suffix == ".md" and extra.name != "SKILL.md":
            errors.append(f"{extra.relative_to(root)}: Skill support Markdown belongs in references/")

    references = skill / "references"
    if any(p.is_file() for p in references.rglob("*.md")):
        routes = []
        for target in _link_targets(body):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            local = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not local or local.startswith("/"):
                continue
            destination = (skill / local).resolve()
            if (
                destination.is_relative_to(references.resolve())
                and destination.is_file()
                and destination.suffix == ".md"
                and not (skill / local).is_symlink()
            ):
                routes.append(local)
        if not routes:
            errors.append(f"{entry.relative_to(root)}: no direct local procedure targets")

    for page in sorted(skill.rglob("*.md")):
        if page.is_symlink():
            continue  # already rejected by the category validator
        relative = page.relative_to(root)
        for target in _link_targets(page.read_text(encoding="utf-8")):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            local = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not local:
                continue
            if local.startswith("/"):
                errors.append(f"{relative}: absolute local link: {target}")
                continue
            destination = (page.parent / local).resolve()
            if not destination.is_relative_to(root):
                errors.append(f"{relative}: link escapes repository: {target}")
            elif not destination.is_file():
                errors.append(f"{relative}: missing Skill link target: {target}")
    return errors



def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    source = root / "src"
    local = root / ".rulesync"

    def read_markdown(path: Path) -> str:
        if not _has_exact_entry(path) or not path.is_file() or path.is_symlink():
            errors.append(f"{path.relative_to(root)}: missing or unsafe entrypoint")
            return ""
        body = path.read_text(encoding="utf-8")
        if not re.sub(r"\A---\r?\n.*?\r?\n---\r?\n", "", body, count=1, flags=re.DOTALL).lstrip().startswith("# "):
            errors.append(f"{path.relative_to(root)}: missing Markdown heading")
        return body

    def validate_children(folder: Path, allowed: set[str]) -> None:
        if not folder.is_dir() or folder.is_symlink():
            errors.append(f"{folder.relative_to(root)}: missing or unsafe source directory")
            return
        for item in folder.iterdir():
            if item.name not in allowed:
                errors.append(f"{item.relative_to(root)}: unexpected source entry")

    def validate_rule(path: Path, *, is_root: bool = False) -> None:
        content = read_markdown(path)
        if not content:
            return
        match = SKILL_FRONTMATTER.match(content)
        if not match:
            errors.append(f"{path.relative_to(root)}: missing Rulesync rule frontmatter")
            return
        metadata = match.group(1)
        expected_root = "true" if is_root else "false"
        if re.findall(r"^root:\s*(true|false)\s*$", metadata, re.MULTILINE) != [expected_root]:
            errors.append(f"{path.relative_to(root)}: expected root: {expected_root}")
        if not re.search(r"^description:\s*\S", metadata, re.MULTILINE):
            errors.append(f"{path.relative_to(root)}: missing Rulesync rule description")

    def validate_subagent(path: Path) -> None:
        content = read_markdown(path)
        if not content:
            return
        match = SKILL_FRONTMATTER.match(content)
        if not match:
            errors.append(f"{path.relative_to(root)}: missing Rulesync subagent frontmatter")
            return
        metadata = match.group(1)
        names = re.findall(r"^name:[ \t]*(.*)$", metadata, re.MULTILINE)
        descriptions = re.findall(r"^description:[ \t]*(.*)$", metadata, re.MULTILINE)
        if len(names) != 1 or names[0].strip().strip("\"'") != path.stem:
            errors.append(f"{path.relative_to(root)}: invalid or mismatched subagent name")
        if len(descriptions) != 1 or not descriptions[0].strip().strip("\"'"):
            errors.append(f"{path.relative_to(root)}: missing or invalid subagent description")

    def validate_native_category(category: Path, kind: str, *, internal: bool = False) -> None:
        if not category.exists() and internal and kind != "rules":
            return
        if not category.is_dir() or category.is_symlink():
            errors.append(f"{category.relative_to(root)}: missing or unsafe native category")
            return
        for item in sorted(category.iterdir()):
            # Curated inputs are managed by Rulesync, not authored source.
            if internal and item.name == ".curated" and item.is_dir() and not item.is_symlink():
                continue
            if item.is_symlink():
                errors.append(f"{item.relative_to(root)}: symlinks are not allowed")
                continue
            if not internal and kind == "subagents" and item.name == ".gitkeep":
                if item.is_file() and item.stat().st_size == 0:
                    continue
            if kind != "skills":
                if not item.is_file() or item.suffix != ".md" or not NAME.fullmatch(item.stem):
                    errors.append(f"{item.relative_to(root)}: invalid asset filename")
                    continue
                if kind == "rules":
                    validate_rule(item, is_root=internal and item.name == "overview.md")
                else:
                    validate_subagent(item)
                continue
            if not item.is_dir() or not NAME.fullmatch(item.name):
                errors.append(f"{item.relative_to(root)}: unexpected Skill entry")
                continue
            for child in item.rglob("*"):
                if child.is_symlink():
                    errors.append(f"{child.relative_to(root)}: symlinks are not allowed")
                if child.name.casefold() in {"index.md", "index.tsv"}:
                    errors.append(f"{child.relative_to(root)}: remove standalone index; use direct discovery")
            entry = item / "SKILL.md"
            if not entry.is_file() or entry.is_symlink():
                errors.append(f"{entry.relative_to(root)}: missing or unsafe asset entrypoint")
                continue
            read_markdown(entry)
            errors.extend(_skill_errors(item, root))

    read_markdown(source / "README.md")
    validate_children(source, {"README.md", *KINDS, *RULESYNC_KINDS})
    for path in sorted(source.rglob("*")):
        if path.name.casefold() in {"index.md", "index.tsv"}:
            errors.append(f"{path.relative_to(root)}: remove standalone index; use direct discovery")
        if path.is_symlink():
            errors.append(f"{path.relative_to(root)}: symlinks are not allowed")

    for kind in KINDS:
        folder = source / kind
        validate_children(folder, {"README.md", "common"})
        if not folder.is_dir() or folder.is_symlink():
            continue
        readme = folder / "README.md"
        if not _has_exact_entry(readme) or not readme.is_file() or readme.is_symlink():
            errors.append(f"src/{kind}: missing or unsafe category entrypoint")
        else:
            read_markdown(readme)
        common = folder / "common"
        if not common.is_dir() or common.is_symlink():
            errors.append(f"{common.relative_to(root)}: missing or unsafe common vendor directory")
            continue
        for item in sorted(common.iterdir()):
            if item.is_symlink() or not item.is_file() or item.suffix != ".md" or not NAME.fullmatch(item.stem):
                errors.append(f"{item.relative_to(root)}: invalid asset filename")
            else:
                read_markdown(item)

    validate_children(local, set(RULESYNC_KINDS))
    for kind in RULESYNC_KINDS:
        folder = source / kind
        validate_children(folder, {"rulesync"})
        validate_native_category(folder / "rulesync", kind)
        validate_native_category(local / kind, kind, internal=True)
    if not (local / "rules/overview.md").is_file():
        errors.append(".rulesync/rules/overview.md: missing local root rule")
    # Rulesync can combine multiple rules into the standard projection.
    # CI regenerates from clean inputs to check its exact content and freshness.
    read_markdown(root / "AGENTS.md")
    return errors


def main() -> int:
    errors = validate(Path(__file__).resolve().parents[1])
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if not errors:
        print("Source layout validation passed.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
