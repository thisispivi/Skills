#!/usr/bin/env python3
"""Make every skill self-contained and build upload zips.

Skills can't reliably read each other's files on every platform, so a plugin's shared/ and scripts/
folders are copied into each of its skills (as references/ and scripts/). Edit the originals in
plugins/<plugin>/shared and plugins/<plugin>/scripts, never the copies.

  python3 tools/sync.py          # copy shared files into every skill of every plugin
  python3 tools/sync.py --zip    # also build dist/<skill>.zip for claude.ai / ChatGPT upload
"""
import shutil, sys, zipfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
plugins = sorted(p.parent.parent for p in ROOT.glob("plugins/*/.claude-plugin/plugin.json"))
all_skills = []
for plugin in plugins:
    skills = sorted(p.parent for p in plugin.glob("skills/*/SKILL.md"))
    all_skills += skills
    for sk in skills:
        for sub, src in (("references", plugin / "shared"), ("scripts", plugin / "scripts")):
            if not src.is_dir(): continue
            dst = sk / sub; marker = dst / "_GENERATED.md"
            # remove only what an earlier sync generated, so a skill's own files in the same folder survive
            if marker.exists():
                old = [l[2:].strip() for l in marker.read_text().splitlines() if l.startswith("- ")]
                if not old: shutil.rmtree(dst)  # pre-list marker: the whole folder was generated
                for name in old:
                    p = dst / name
                    if p.is_dir(): shutil.rmtree(p)
                    elif p.exists(): p.unlink()
            shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
            names = sorted(p.name for p in src.iterdir() if p.name != "__pycache__")
            marker.write_text(f"Copied from {src.relative_to(ROOT).as_posix()} by tools/sync.py. Edit the originals there.\n\n" + "".join(f"- {n}\n" for n in names), newline="\n")
    # travel-skills: the dossier's stylesheet is shared by the other trip skills
    dossier_assets = plugin / "skills" / "trip-dossier" / "assets"
    if dossier_assets.is_dir():
        for sk in skills:
            if sk.name == "trip-dossier": continue
            if (sk / "assets").exists(): shutil.rmtree(sk / "assets")
            shutil.copytree(dossier_assets, sk / "assets", ignore=shutil.ignore_patterns("trip.example.json"))
    print(f"synced {plugin.name}:", ", ".join(s.name for s in skills))
if "--zip" in sys.argv:
    dist = ROOT / "dist"; dist.mkdir(exist_ok=True)
    for sk in all_skills:
        z = dist / f"{sk.name}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
            for p in sk.rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts: f.write(p, pathlib.Path(sk.name) / p.relative_to(sk))
        print("zip:", z.relative_to(ROOT))
