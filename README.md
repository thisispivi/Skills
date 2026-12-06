# Skills

All my agent skills in one place, packaged as plugins for Claude Code (and usable in claude.ai, ChatGPT and Codex through the open [Agent Skills](https://agentskills.io) format).

| Plugin | What it does | Skills |
|--------|--------------|--------|
| [`dev-skills`](plugins/dev-skills/README.md) | For any language: research skills that audit code, security and UX or propose features from web research, and execute skills that refactor, solve issues and PRs, and ship through branches, PRs and green CI | 9 |
| [`travel-skills`](plugins/travel-skills/README.md) | Explore and plan trips with real, sourced prices; dossier as page, PDF or Markdown | 3 |

## Install

### Claude Code

Add this repository as a marketplace once, then install the plugins you want:

```
/plugin marketplace add thisispivi/Skills
/plugin install dev-skills@thisispivi
/plugin install travel-skills@thisispivi
```

Update later with `/plugin marketplace update thisispivi`.

To have a project offer these plugins to everyone who opens it, add to its `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "thisispivi": { "source": { "source": "github", "repo": "thisispivi/Skills" } }
  },
  "enabledPlugins": { "dev-skills@thisispivi": true }
}
```

### Claude apps (claude.ai, desktop, mobile)

Download the skill zips from the [latest release](https://github.com/thisispivi/Skills/releases/latest) and upload each one as a custom skill in Claude's skills settings.

### ChatGPT and Codex

See each plugin's README.

## Layout

```
.claude-plugin/marketplace.json   the marketplace: lists every plugin
plugins/<plugin>/                 one folder per plugin
  .claude-plugin/plugin.json      Claude Code manifest
  skills/<skill>/SKILL.md         the skills
  shared/, scripts/               optional: copied into each skill by tools/sync.py
tools/sync.py                     syncs shared files into skills, builds dist/*.zip
```

## Adding a skill or plugin

- New skill: `plugins/<plugin>/skills/<skill-name>/SKILL.md` with `name` (same as the folder) and a `description` that says what it does and when to use it.
- New plugin: `plugins/<name>/.claude-plugin/plugin.json`, then add it to `.claude-plugin/marketplace.json`.
- Files several skills need: put them in the plugin's `shared/` or `scripts/` and run `python3 tools/sync.py`. Never edit the generated copies (they contain `_GENERATED.md`).
- Check with `claude plugin validate .` before pushing.

## Release

Bump `version` in the changed plugins' `plugin.json` files (both the `.claude-plugin/` one and the portable one, where present) and push a tag (`git tag v1.0.0 && git push --tags`). `.github/workflows/release.yml` builds the zips and attaches them to a GitHub release. Claude Code users get the update with `/plugin marketplace update`.
