"""Check skill metadata, shared catalogue copies, and relative Markdown links.

Run from the repository root: python scripts/validate.py
Uses only the Python standard library.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
# Each skill must work when installed alone, so shared material is copied into
# every skill folder. Each source file below must match all of its copies.
GLOBAL_REFS = "skills/global-web-policies/references"
COPIES = {
    "skills/global-web-policies/references/policy-tells.md": [
        f"skills/{name}/references/policy-tells.md"
        for name in ("eu-website-terms", "eu-privacy-notice", "eu-cookie-policy")
    ],
    "skills/global-web-policies/references/model-policies.md": [
        f"skills/{name}/references/model-policies.md"
        for name in ("eu-website-terms", "eu-privacy-notice", "eu-cookie-policy")
    ],
    "JURISDICTIONS.md": [
        f"skills/{name}/references/jurisdictions.md"
        for name in (
            "eu-website-terms",
            "eu-privacy-notice",
            "eu-cookie-policy",
            "global-web-policies",
        )
    ],
    "skills/eu-website-terms/references/legal-basis.md": [f"{GLOBAL_REFS}/eu-terms-legal-basis.md"],
    "skills/eu-privacy-notice/references/legal-basis.md": [f"{GLOBAL_REFS}/eu-privacy-legal-basis.md"],
    "skills/eu-cookie-policy/references/legal-basis.md": [f"{GLOBAL_REFS}/eu-cookies-legal-basis.md"],
}
REPO_URLS = (
    "github.com/ecabanerof/eu-web-policy-skills",
    "raw.githubusercontent.com/ecabanerof/eu-web-policy-skills",
)
LINK = re.compile(r"\]\(([^)\s]+)\)")
HTML_LINK = re.compile(r"""<(?:a|img)\b[^>]*?\s(?:href|src)=(["'])([^"']+)\1""")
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


def normalized(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def check_shared(errors):
    for source, copies in COPIES.items():
        original = normalized(ROOT / source)
        for copy in copies:
            path = ROOT / copy
            if not path.is_file():
                errors.append(f"{copy}: missing copy of {source}")
            elif normalized(path) != original:
                errors.append(f"{copy}: differs from {source}")


def check_self_contained(errors):
    # Skills must not tell the agent to fetch this repository at runtime.
    for path in sorted(SKILLS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if any(url in text for url in REPO_URLS):
            errors.append(f"{path.relative_to(ROOT)}: links to the repository instead of a bundled file")


def check_links(errors):
    for page in sorted(ROOT.rglob("*.md")):
        if ".git" in page.parts:
            continue
        text = page.read_text(encoding="utf-8")
        targets = LINK.findall(text) + [target for _, target in HTML_LINK.findall(text)]
        relative = page.relative_to(ROOT)
        bundle = SKILLS / relative.parts[1] if page.is_relative_to(SKILLS) else ROOT
        for target in targets:
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, fragment = target.partition("#")
            resolved = (page.parent / path).resolve() if path else page
            if not resolved.is_relative_to(bundle):
                errors.append(f"{relative}: link leaves its bundle {target}")
                continue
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
    check_self_contained(errors)
    check_links(errors)
    for error in errors:
        print(error)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
