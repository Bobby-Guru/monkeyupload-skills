"""Validate the public skill structure and local Markdown references. No network or credentials."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def validate():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    result = []
    for item in catalog["skills"]:
        folder = ROOT / item["path"]
        if not folder.resolve().is_relative_to((ROOT / "skills").resolve()):
            raise ValueError("Skill path must remain under skills/")
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not match:
            raise ValueError("SKILL.md requires YAML frontmatter")
        header = match.group(1)
        if not re.search(r"^name: " + re.escape(folder.name) + r"$", header, re.M):
            raise ValueError("Skill name must match its folder")
        if not re.search(r"^description: .+", header, re.M):
            raise ValueError("A useful description is required")
        if not re.fullmatch(r"[a-z0-9-]{1,63}", folder.name):
            raise ValueError("Invalid skill name")
        if not re.fullmatch(r"\d+\.\d+\.\d+", item["version"]):
            raise ValueError("Version must be major.minor.patch")
        for path in folder.rglob("*"):
            if path.is_symlink():
                raise ValueError("Skill archives must not follow symlinks")
        result.append((item, folder))
    for path in ROOT.rglob("*.md"):
        if any(part in (".git", "dist") for part in path.relative_to(ROOT).parts):
            continue
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            dest = (path.parent / target.split("#")[0]).resolve()
            if not dest.is_relative_to(ROOT.resolve()) or not dest.exists():
                raise ValueError(f"Missing or outside-repository link: {path.name}: {target}")
    return result

if __name__ == "__main__":
    items = validate()
    print(f"Validated {len(items)} skill, names, versions and local links")
