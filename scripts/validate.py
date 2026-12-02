"""Check skill metadata, shared catalogue copies, and relative Markdown links.

Run from the repository root: python scripts/validate.py
Uses only the Python standard library.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SHARED_FILES = ["references/policy-tells.md"]
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#+\s+(.*)$", re.MULTILINE)


def anchor(heading):
    text = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return text.replace(" ", "-")


def check_skills(errors):
    for skill in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        entry = skill / "SKILL.md"
        if not entry.is_file():
            errors.append(f"{skill.name}: missing SKILL.md")
            continue
        text = entry.read_text(encoding="utf-8")
        match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
        if not match:
            errors.append(f"{skill.name}: missing frontmatter")
            continue
        fields = dict(
            line.split(":", 1) for line in match.group(1).splitlines() if ":" in line
        )
        if fields.get("name", "").strip() != skill.name:
            errors.append(f"{skill.name}: frontmatter name does not match the folder")
        if not fields.get("description", "").strip():
            errors.append(f"{skill.name}: empty description")


def check_shared(errors):
    for relative in SHARED_FILES:
        copies = {p.parent.parent.name: p.read_bytes() for p in SKILLS.glob(f"*/{relative}")}
        skills = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        for missing in sorted(skills - copies.keys()):
            errors.append(f"{missing}: missing {relative}")
        if len(set(copies.values())) > 1:
            errors.append(f"{relative} differs between skill folders")


def check_links(errors):
    for page in sorted(ROOT.rglob("*.md")):
        if ".git" in page.parts:
            continue
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, fragment = target.partition("#")
            resolved = (page.parent / path).resolve() if path else page
            if not resolved.exists():
                errors.append(f"{page.relative_to(ROOT)}: broken link {target}")
                continue
            if fragment and resolved.suffix == ".md":
                headings = HEADING.findall(resolved.read_text(encoding="utf-8"))
                if fragment not in {anchor(h) for h in headings}:
                    errors.append(f"{page.relative_to(ROOT)}: missing anchor {target}")


def main():
    errors = []
    check_skills(errors)
    check_shared(errors)
    check_links(errors)
    for error in errors:
        print(error)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
