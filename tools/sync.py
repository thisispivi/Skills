#!/usr/bin/env python3
"""Make every skill self-contained and build upload zips.

Skills can't reliably read each other's files on every platform, so a plugin's shared/ and scripts/
folders are copied into its skills (as references/ and scripts/). Edit the originals in
plugins/<plugin>/shared and plugins/<plugin>/scripts, never the copies.

Plugins listed in SELECTIVE get only the shared files and scripts a skill names (by file name, in its
own files or in the shared files it already receives); other plugins get everything.

Zips drop the frontmatter keys only Claude Code understands, so portable hosts accept them.

  python3 tools/sync.py          # copy shared files into every skill of every plugin
  python3 tools/sync.py --zip    # also build dist/<skill>.zip for claude.ai / ChatGPT upload
"""
import pathlib
import shutil
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SELECTIVE = {"dev-skills"}
CLAUDE_ONLY_KEYS = ("argument-hint:", "disable-model-invocation:")
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc")


def remove_generated(dst):
    """Delete what an earlier sync copied into dst, keeping the skill's own files."""
    marker = dst / "_GENERATED.md"
    if not marker.exists():
        return
    old = [line[2:].strip() for line in marker.read_text(encoding="utf-8").splitlines() if line.startswith("- ")]
    if not old:
        shutil.rmtree(dst)
        return
    for name in old + ["_GENERATED.md"]:
        path = dst / name
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    if not any(dst.iterdir()):
        dst.rmdir()


def own_text(skill):
    """Return the text of the skill's own Markdown files."""
    return "\n".join(p.read_text(encoding="utf-8") for p in skill.rglob("*.md"))


def needed(skill, shared, scripts):
    """Return (shared names, script names) the skill refers to, following shared-file references."""
    text = own_text(skill)
    files = {p.name: p for p in shared if p.is_file()}
    picked = set()
    while True:
        new = {name for name in files if name not in picked and name in text}
        if not new:
            break
        picked |= new
        text += "\n".join(files[name].read_text(encoding="utf-8") for name in sorted(new))
    return sorted(picked), sorted(p.name for p in scripts if p.name in text)


def copy(names, src, dst):
    """Copy the named entries of src into dst and write the marker listing them."""
    if not names:
        return
    dst.mkdir(parents=True, exist_ok=True)
    for name in names:
        path = src / name
        if path.is_dir():
            shutil.copytree(path, dst / name, dirs_exist_ok=True, ignore=IGNORE)
        else:
            shutil.copy2(path, dst / name)
    header = f"Copied from {src.relative_to(ROOT).as_posix()} by tools/sync.py. Edit the originals there.\n\n"
    (dst / "_GENERATED.md").write_text(header + "".join(f"- {n}\n" for n in names), encoding="utf-8", newline="\n")


def entries(folder):
    """List a source folder's entries, skipping caches."""
    if not folder.is_dir():
        return []
    return sorted((p for p in folder.iterdir() if p.name != "__pycache__"), key=lambda p: p.name)


def sync_plugin(plugin):
    """Copy shared files and scripts into each skill of one plugin; return its skills."""
    skills = sorted(p.parent for p in plugin.glob("skills/*/SKILL.md"))
    shared, scripts = entries(plugin / "shared"), entries(plugin / "scripts")
    for skill in skills:
        remove_generated(skill / "references")
        remove_generated(skill / "scripts")
        if plugin.name in SELECTIVE:
            ref_names, script_names = needed(skill, shared, scripts)
        else:
            ref_names, script_names = [p.name for p in shared], [p.name for p in scripts]
        copy(ref_names, plugin / "shared", skill / "references")
        copy(script_names, plugin / "scripts", skill / "scripts")
    dossier_assets = plugin / "skills" / "trip-dossier" / "assets"
    if dossier_assets.is_dir():
        for skill in skills:
            if skill.name == "trip-dossier":
                continue
            if (skill / "assets").exists():
                shutil.rmtree(skill / "assets")
            shutil.copytree(dossier_assets, skill / "assets", ignore=shutil.ignore_patterns("trip.example.json"))
    print(f"synced {plugin.name}:", ", ".join(s.name for s in skills))
    return skills


def portable(skill_md):
    """Return SKILL.md bytes without Claude Code-only frontmatter keys."""
    data = skill_md.read_bytes()
    lines = data.splitlines(keepends=True)
    end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == b"---")
    keys = tuple(k.encode() for k in CLAUDE_ONLY_KEYS)
    head = [line for line in lines[1:end] if not line.startswith(keys)]
    return b"".join(lines[:1] + head + lines[end:])


def build_zip(skill, dist):
    """Write dist/<skill>.zip with the skill folder at its root."""
    target = dist / f"{skill.name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            arcname = (pathlib.Path(skill.name) / path.relative_to(skill)).as_posix()
            if path.name == "SKILL.md" and path.parent == skill:
                zf.writestr(arcname, portable(path))
            else:
                zf.write(path, arcname)
    print("zip:", target.relative_to(ROOT))


def main():
    """Sync every plugin and optionally build the zips."""
    plugins = sorted(p.parent.parent for p in ROOT.glob("plugins/*/.claude-plugin/plugin.json"))
    all_skills = [skill for plugin in plugins for skill in sync_plugin(plugin)]
    if "--zip" in sys.argv:
        dist = ROOT / "dist"
        dist.mkdir(exist_ok=True)
        for skill in all_skills:
            build_zip(skill, dist)


if __name__ == "__main__":
    main()
