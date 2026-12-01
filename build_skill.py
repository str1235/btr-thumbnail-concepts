"""Build SKILL.md and btr-thumbnail-concepts-skill.zip from INSTRUCTIONS.md + the example files.

All files live in the repo root (no folders). Run from the repo root:  python3 build_skill.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_NAME = "btr-thumbnail-concepts"
EXAMPLES = ["01-frankenstein-btr-creations.md", "02-below-btr-vibes.md"]
DESCRIPTION = (
    "Use when the user pastes a Telugu movie script for BTR Creations or BTR Vibes "
    "YouTube channels and wants thumbnail concepts, AI image prompts, titles, "
    "description, hashtags or tags."
)

body = (ROOT / "INSTRUCTIONS.md").read_text(encoding="utf-8")
body = body.replace("in the same folder as this file", "in this skill's `examples/` folder")
skill_md = f"---\nname: {SKILL_NAME}\ndescription: {DESCRIPTION}\n---\n\n{body}"
(ROOT / "SKILL.md").write_text(skill_md, encoding="utf-8")

zip_path = ROOT / f"{SKILL_NAME}-skill.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(f"{SKILL_NAME}/SKILL.md", skill_md)
    for name in EXAMPLES:
        z.write(ROOT / name, f"{SKILL_NAME}/examples/{name}")
print("built", zip_path)
