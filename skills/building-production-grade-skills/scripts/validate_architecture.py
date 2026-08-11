#!/usr/bin/env python3
import re
import sys
from pathlib import Path


LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def validate_skill(skill_dir: Path) -> list[str]:
    skill_dir = Path(skill_dir)
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not frontmatter:
        return ["invalid or missing SKILL.md frontmatter"]
    header = frontmatter.group(1)
    description = next((line.split(":", 1)[1].strip() for line in header.splitlines() if line.startswith("description:")), "")
    if "Use when" not in description:
        errors.append("description must contain 'Use when'")

    for target in LINK_RE.findall(text):
        if "://" in target or target.startswith("#"):
            continue
        clean = target.split("#", 1)[0]
        if clean and not (skill_dir / clean).exists():
            errors.append(f"missing referenced file: {clean}")

    lower = text.lower()
    if "connector" in lower and not ("unavailable fallback" in lower or "connector fallbacks" in lower):
        errors.append("connector use requires an unavailable fallback")

    if "multiple artifacts" in lower or "two or more outputs" in lower or "multi-artifact" in lower:
        if not (skill_dir / "templates/artifact-schema.json").is_file():
            errors.append("multi-artifact skill requires templates/artifact-schema.json")

    eval_root = skill_dir / "evals/rubrics"
    if eval_root.exists():
        if not (eval_root / "shared.csv").is_file():
            errors.append("evals require shared rubric")
        if not any(path.name != "shared.csv" for path in eval_root.glob("*.csv")):
            errors.append("evals require domain rubric")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_architecture.py SKILL_DIR", file=sys.stderr)
        return 2
    errors = validate_skill(Path(sys.argv[1]))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: production architecture contracts are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
