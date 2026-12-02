"""Build or verify the individual skill ZIPs for Claude uploads."""

import argparse
import json
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = ROOT / "downloads"


def skill_entries():
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "skills"], cwd=ROOT, encoding="utf-8"
    )
    license_text = (ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n")
    skills = {}
    for name in sorted(set(tracked.split("\0")) - {""}):
        path = ROOT / name
        relative = path.relative_to(ROOT / "skills")
        if len(relative.parts) < 2:
            raise ValueError(f"Expected a file inside a skill directory: {name}")
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"Cannot package a symbolic link: {name}")
        skill = relative.parts[0]
        entries = skills.setdefault(skill, {f"{skill}/LICENSE": license_text})
        contents = path.read_bytes()
        if path.suffix == ".md":
            contents = contents.replace(b"\r\n", b"\n")
        entries[relative.as_posix()] = contents
    for skill, entries in skills.items():
        if f"{skill}/SKILL.md" not in entries:
            raise ValueError(f"Missing tracked skill entry point: {skill}/SKILL.md")
    return skills


def archive_matches(path, entries, version_comment):
    try:
        with ZipFile(path) as archive:
            return (
                archive.comment == version_comment
                and sorted(archive.namelist()) == sorted(entries)
                and all(archive.read(name) == contents for name, contents in entries.items())
            )
    except (FileNotFoundError, BadZipFile):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the published ZIPs")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version_comment = f"{manifest['name']} {manifest['version']}".encode("ascii")
    skills = skill_entries()
    if not skills:
        parser.error("No tracked skills found.")
    if args.check:
        expected = {DOWNLOADS / f"{skill}.zip" for skill in skills}
        stale = expected.symmetric_difference(DOWNLOADS.glob("*.zip"))
        stale.update(
            path for path in expected if not archive_matches(path, skills[path.stem], version_comment)
        )
        for path in sorted(stale):
            print(f"{path.relative_to(ROOT)}: missing, outdated, or unexpected ZIP")
        if stale:
            print("Regenerate the skill ZIPs with python scripts/package_skills.py.")
            return 1
        print(f"Verified {len(skills)} skill ZIPs.")
        return 0

    DOWNLOADS.mkdir(exist_ok=True)
    for skill, entries in skills.items():
        path = DOWNLOADS / f"{skill}.zip"
        with ZipFile(path, "w") as archive:
            archive.comment = version_comment
            for name, contents in sorted(entries.items()):
                archive.writestr(ZipInfo(name), contents, compress_type=ZIP_DEFLATED)
        print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
