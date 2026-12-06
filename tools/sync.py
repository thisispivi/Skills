#!/usr/bin/env python3
"""Make every skill self-contained and build upload zips.

Skills can't reliably read each other's files on every platform, so the shared references
and scripts are copied into each skill. Edit files in shared/ and scripts/, never the copies.

  python3 tools/sync.py          # copy shared/ and scripts/ into skills/*/
  python3 tools/sync.py --zip    # also build dist/<skill>.zip for claude.ai / ChatGPT upload
"""
import shutil, sys, zipfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
skills = sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
for sk in skills:
    for sub, src in (("references", ROOT / "shared"), ("scripts", ROOT / "scripts")):
        dst = sk / sub
        if dst.exists(): shutil.rmtree(dst)
        shutil.copytree(src, dst)
        (dst / "_GENERATED.md").write_text(f"Copied from /{src.name} by tools/sync.py. Edit the originals there.\n")
dossier_assets = ROOT / "skills" / "trip-dossier" / "assets"
for sk in skills:
    if sk.name == "trip-dossier": continue
    if (sk / "assets").exists(): shutil.rmtree(sk / "assets")
    shutil.copytree(dossier_assets, sk / "assets", ignore=shutil.ignore_patterns("trip.example.json"))
print("synced:", ", ".join(s.name for s in skills))
if "--zip" in sys.argv:
    dist = ROOT / "dist"; dist.mkdir(exist_ok=True)
    for sk in skills + sorted(p.parent for p in ROOT.glob("plugins/*/skills/*/SKILL.md")):
        z = dist / f"{sk.name}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
            for p in sk.rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts: f.write(p, pathlib.Path(sk.name) / p.relative_to(sk))
        print("zip:", z.relative_to(ROOT))
