from __future__ import annotations

import re
import sys
from pathlib import Path


ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "metadata",
    "allowed-tools",
}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
OWNED_SKILL_REF_PATTERN = re.compile(r"\bmakis-digital-[a-z0-9]+(?:-[a-z0-9]+)*\b")
AGENTS_TOTAL_PATTERN = re.compile(r"(\d+) top-level skills")
AGENTS_OWNED_PATTERN = re.compile(r"(\d+) Makis Digital")
README_OWNED_PATTERN = re.compile(r"all (\d+) Makis Digital skills")

REGISTRY_SURFACES: tuple[tuple[str, bool], ...] = (
    ("CATALOG.md", True),
    ("README.md", False),
    ("agents/makis-dev-agent.md", True),
    ("skills/makis-digital-dev-rules/SKILL.md", True),
    ("skills/makis-digital-dev-rules/references/skill-catalog.md", True),
    ("skills/makis-digital-agent-central/SKILL.md", True),
    ("skills/makis-digital-agent-central/references/knowledge/skill-catalog.md", True),
)
SYNCED_AGENT_CENTRAL_FILES = ("skill-catalog.md", "workflows.md")


def parse_frontmatter(skill_path: Path) -> dict[str, object]:
    content = skill_path.read_text(encoding="utf-8")
    lines = content.splitlines()

    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter")

    try:
        closing_index = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration as exc:
        raise ValueError("SKILL.md frontmatter is not closed") from exc

    frontmatter_lines = lines[1:closing_index]
    data: dict[str, object] = {}
    current_map_key: str | None = None

    for raw_line in frontmatter_lines:
        if not raw_line.strip():
            continue

        if raw_line.startswith("  "):
            if current_map_key is None:
                raise ValueError(f"Unexpected indented line in frontmatter: {raw_line}")

            nested = raw_line.strip()
            if ":" not in nested:
                raise ValueError(f"Invalid nested frontmatter line: {raw_line}")

            nested_key, nested_value = nested.split(":", 1)
            nested_key = nested_key.strip()
            nested_value = nested_value.strip().strip('"')

            nested_map = data.setdefault(current_map_key, {})
            if not isinstance(nested_map, dict):  # pragma: no cover — defensive: metadata is always initialised as {}
                raise ValueError(f"Frontmatter key '{current_map_key}' does not support nested values")

            nested_map[nested_key] = nested_value
            continue

        if ":" not in raw_line:
            raise ValueError(f"Invalid frontmatter line: {raw_line}")

        key, value = raw_line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_map_key = None

        if key not in ALLOWED_FRONTMATTER_KEYS:
            raise ValueError(
                f"Unexpected key '{key}'. Allowed keys: {', '.join(sorted(ALLOWED_FRONTMATTER_KEYS))}"
            )

        if key == "metadata":
            data[key] = {}
            current_map_key = key
            continue

        data[key] = value.strip('"')

    return data


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"

    if not skill_file.exists():
        return [f"{skill_dir.name}: missing SKILL.md"]

    try:
        frontmatter = parse_frontmatter(skill_file)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = str(frontmatter.get("name", "")).strip()
    description = str(frontmatter.get("description", "")).strip()
    metadata = frontmatter.get("metadata", {})

    if not name:
        errors.append(f"{skill_dir.name}: missing required 'name'")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name must match directory name")
    elif not NAME_PATTERN.fullmatch(name):
        errors.append(f"{skill_dir.name}: invalid skill name format")

    if not description:
        errors.append(f"{skill_dir.name}: missing required 'description'")
    elif len(description) > 1024:
        errors.append(f"{skill_dir.name}: description exceeds 1024 characters")

    if "license" in frontmatter and not str(frontmatter["license"]).strip():
        errors.append(f"{skill_dir.name}: license cannot be empty")

    if metadata and not isinstance(metadata, dict):  # pragma: no cover — defensive: parse_frontmatter always returns a dict for metadata
        errors.append(f"{skill_dir.name}: metadata must be a map")

    agents_yaml = skill_dir / "agents" / "openai.yaml"
    if not agents_yaml.exists():
        errors.append(f"{skill_dir.name}: missing agents/openai.yaml")

    return errors


def validate_registry_sync(
    repo_root: Path,
    owned_skill_names: list[str],
    total_skill_count: int,
) -> list[str]:
    errors: list[str] = []
    owned_set = set(owned_skill_names)

    for rel_path, check_extra in REGISTRY_SURFACES:
        surface = repo_root / rel_path
        if not surface.exists():
            continue

        content = surface.read_text(encoding="utf-8")
        referenced = set(OWNED_SKILL_REF_PATTERN.findall(content))

        for missing in sorted(owned_set - referenced):
            errors.append(f"{rel_path}: missing skill registration for '{missing}'")

        if check_extra:
            for extra in sorted(referenced - owned_set):
                errors.append(f"{rel_path}: unknown skill reference '{extra}'")

    dev_rules_refs = repo_root / "skills" / "makis-digital-dev-rules" / "references"
    agent_central_knowledge = (
        repo_root / "skills" / "makis-digital-agent-central" / "references" / "knowledge"
    )
    for filename in SYNCED_AGENT_CENTRAL_FILES:
        src = dev_rules_refs / filename
        dst = agent_central_knowledge / filename
        if src.exists() and dst.exists():
            if src.read_text(encoding="utf-8").splitlines() != dst.read_text(encoding="utf-8").splitlines():
                errors.append(
                    f"skills/makis-digital-agent-central/references/knowledge/{filename}: "
                    "out of sync with makis-digital-dev-rules (run: make sync-knowledge)"
                )

    agents_md = repo_root / "AGENTS.md"
    if agents_md.exists():
        agents_text = agents_md.read_text(encoding="utf-8")
        total_match = AGENTS_TOTAL_PATTERN.search(agents_text)
        if total_match and int(total_match.group(1)) != total_skill_count:
            errors.append(
                f"AGENTS.md: top-level skills count is {total_match.group(1)}, expected {total_skill_count}"
            )
        owned_match = AGENTS_OWNED_PATTERN.search(agents_text)
        if owned_match and int(owned_match.group(1)) != len(owned_skill_names):
            errors.append(
                f"AGENTS.md: Makis Digital skills count is {owned_match.group(1)}, expected {len(owned_skill_names)}"
            )

    readme_md = repo_root / "README.md"
    if readme_md.exists():
        readme_text = readme_md.read_text(encoding="utf-8")
        readme_match = README_OWNED_PATTERN.search(readme_text)
        if readme_match and int(readme_match.group(1)) != len(owned_skill_names):
            errors.append(
                f"README.md: agent table skill count is {readme_match.group(1)}, expected {len(owned_skill_names)}"
            )

    return errors


def validate_knowledge_sync(skills_root: Path, owned_skill_dirs: list[Path]) -> list[str]:
    source_knowledge = skills_root / "makis-digital-dev-rules" / "references" / "knowledge"
    if not source_knowledge.exists():
        return []

    source_files = {
        path.name: path.read_text(encoding="utf-8").splitlines()
        for path in sorted(source_knowledge.glob("*.md"))
    }
    errors: list[str] = []

    for skill_dir in owned_skill_dirs:
        if skill_dir.name == "makis-digital-dev-rules" or (skill_dir / ".no-sync").exists():
            continue

        dest_knowledge = skill_dir / "references" / "knowledge"
        for filename, expected_lines in source_files.items():
            dest_file = dest_knowledge / filename
            if not dest_file.exists():
                errors.append(
                    f"{skill_dir.name}: missing knowledge file references/knowledge/{filename} "
                    "(run: make sync-knowledge)"
                )
            elif dest_file.read_text(encoding="utf-8").splitlines() != expected_lines:
                errors.append(
                    f"{skill_dir.name}: out-of-sync knowledge file references/knowledge/{filename} "
                    "(run: make sync-knowledge)"
                )

    return errors


def main() -> int:  # pragma: no cover
    repo_root = Path(__file__).resolve().parent.parent
    skills_root = repo_root / "skills"

    if not skills_root.exists():
        print("skills directory not found", file=sys.stderr)
        return 1

    all_skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
    skill_dirs = [path for path in all_skill_dirs if path.name.startswith("makis-digital-")]
    if not skill_dirs:
        print("No Makis Digital skill directories found", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for skill_dir in skill_dirs:
        all_errors.extend(validate_skill(skill_dir))

    all_errors.extend(
        validate_registry_sync(repo_root, [path.name for path in skill_dirs], len(all_skill_dirs))
    )
    all_errors.extend(validate_knowledge_sync(skills_root, skill_dirs))

    if all_errors:
        print("Skill validation failed:", file=sys.stderr)
        for error in all_errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_dirs)} owned skill(s) successfully.")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
