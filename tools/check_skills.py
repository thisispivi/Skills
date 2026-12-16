#!/usr/bin/env python3
"""Check every skill's frontmatter and links; exit 1 with a list of problems.

Catches what silently breaks a skill: frontmatter that YAML can't parse (Claude Code then drops it),
a name that differs from the folder, a description over the portable limit, and links to files that
don't exist.

  python3 tools/check_skills.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
KEY = re.compile(r"^([A-Za-z][\w-]*):(?:\s(.*))?$")
LINK = re.compile(r"\]\(((?:references|scripts|assets)/[^)#\s]+)\)")
KNOWN_KEYS = {"name", "description", "argument-hint", "disable-model-invocation", "license", "compatibility", "metadata", "allowed-tools"}
MAX_DESCRIPTION = 1024


def frontmatter(text):
    """Return the frontmatter lines, or None when the file has none."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    return lines[1:end]


def plain_scalar_problem(value):
    """Explain why an unquoted YAML value would not parse as one plain string, or return None."""
    if value[:1] in "\"'":
        return None if value[-1:] == value[:1] and len(value) > 1 else "unterminated quote"
    if value[:1] in "&*!|>%@`#{[,?-" and value not in ("-",):
        return "starts with a YAML indicator %r; quote it" % value[0]
    if ": " in value or value.endswith(":"):
        return "contains ': '; quote the value or reword"
    if " #" in value:
        return "contains ' #', which YAML reads as a comment; quote it"
    return None


def check_skill(skill_md):
    """Return the problems of one SKILL.md."""
    rel = skill_md.relative_to(ROOT).as_posix()
    text = skill_md.read_text(encoding="utf-8")
    lines = frontmatter(text)
    if lines is None:
        return ["%s: no frontmatter starting on line 1" % rel]
    problems, fields = [], {}
    for line in lines:
        match = KEY.match(line)
        if not match:
            problems.append("%s: frontmatter line not a single 'key: value': %r" % (rel, line[:60]))
            continue
        key, value = match.group(1), (match.group(2) or "").strip()
        fields[key] = value.strip("\"'")
        if key not in KNOWN_KEYS:
            problems.append("%s: unknown frontmatter key %s" % (rel, key))
        issue = plain_scalar_problem(value) if value else None
        if issue:
            problems.append("%s: %s %s" % (rel, key, issue))
    folder = skill_md.parent.name
    if fields.get("name") != folder:
        problems.append("%s: name %r must equal folder %r" % (rel, fields.get("name"), folder))
    elif not NAME.match(folder) or len(folder) > 64:
        problems.append("%s: name must be lowercase letters, digits and single hyphens, max 64" % rel)
    description = fields.get("description", "")
    if not description:
        problems.append("%s: description missing" % rel)
    elif len(description) > MAX_DESCRIPTION:
        problems.append("%s: description is %d chars, max %d" % (rel, len(description), MAX_DESCRIPTION))
    for target in LINK.findall(text):
        if not (skill_md.parent / target).exists():
            problems.append("%s: broken link %s" % (rel, target))
    return problems


def main():
    """Check all skills of all plugins."""
    skills = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
    problems = [p for skill in skills for p in check_skill(skill)]
    for problem in problems:
        print(problem)
    print("%d skills checked, %d problems" % (len(skills), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
