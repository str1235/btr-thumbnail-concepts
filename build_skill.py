"""Build skill/btr-thumbnail-concepts/ and its .zip from INSTRUCTIONS.md + examples/.

Run from the repo root:  python3 build_skill.py
"""
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_NAME = "btr-thumbnail-concepts"
SKILL_DIR = ROOT / "skill" / SKILL_NAME
DESCRIPTION = (
    "Use when the user pastes a Telugu movie script for BTR Creations or BTR Vibes "
    "YouTube channels and wants thumbnail concepts, AI image prompts, titles, "
    "description, hashtags or tags."
)

body = (ROOT / "INSTRUCTIONS.md").read_text(encoding="utf-8")
body = body.replace("the two worked examples in `examples/`", "the two worked examples in this skill's `examples/` folder")

if SKILL_DIR.exists():
    shutil.rmtree(SKILL_DIR)
(SKILL_DIR / "examples").mkdir(parents=True)

(SKILL_DIR / "SKILL.md").write_text(
    f"---\nname: {SKILL_NAME}\ndescription: {DESCRIPTION}\n---\n\n{body}", encoding="utf-8"
)
for f in sorted((ROOT / "examples").glob("*.md")):
    shutil.copy(f, SKILL_DIR / "examples" / f.name)

zip_path = ROOT / "skill" / f"{SKILL_NAME}.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SKILL_DIR.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(SKILL_DIR.parent))
print("built", zip_path)
