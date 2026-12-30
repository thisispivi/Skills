# Skills

All my agent skills in one place, packaged as plugins for Claude Code (and usable in claude.ai, ChatGPT and Codex through the open [Agent Skills](https://agentskills.io) format).

**Built mainly for Claude Code.** There the skills have a real browser and run their scripts. In Claude chat, ChatGPT and Codex they work with limits (see [Install](#install)).

| Plugin | What it does | Skills |
|--------|--------------|--------|
| [`dev-skills`](plugins/dev-skills/README.md) | For any language: configure a repo once, research and plan changes (one full audit or single ones for code, security with a release verdict, UX, repository and releases, legal readiness; local pen-test, feature ideas, new-project design) as approved epics, then one solver ships each epic as a PR through green checks | 13 |
| [`travel-skills`](plugins/travel-skills/README.md) | Explore and plan trips with real, sourced prices; dossier as page, PDF or Markdown | 3 |

## Install

### Claude Code

For a reviewed local Dev Skills checkout, start with `python tools/install.py recommended --dry-run`. See the [v4 guide](docs/dev-skills-v4.md) and [profiles, privacy and troubleshooting](docs/dev-skills-v3.md) before applying changes.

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

### Claude chat (claude.ai, desktop Chat tab, Cowork)

No zip needed: Customize → Plugins → Add → Add marketplace → Add from a repository → `thisispivi/Skills`, then install the plugins from Discover. Turn on **Sync automatically** to get new versions. The skills work in web chat, the desktop Chat tab and Cowork; pick one with `/` or `+`, or just ask ("plan my trip to Lisbon").

Chat has no real browser, so the travel skills can't confirm prices on airline sites and use web-search prices marked as unverified. Hooks and sub-agents don't run in chat.

Without the marketplace: download the skill zips from the [latest release](https://github.com/thisispivi/Skills/releases/latest) and upload each one in Claude's skills settings (turn on code execution first). Re-upload them after each release.

### Codex

No zip needed: ask Codex `$skill-installer install https://github.com/thisispivi/Skills/tree/main/plugins/<plugin>/skills/<skill>` for each skill, then restart Codex.

### ChatGPT

Plugins → Skills → Add → Upload from your computer, one zip per skill from the [latest release](https://github.com/thisispivi/Skills/releases/latest). For the desktop app's personal plugins, see each plugin's README.

## Layout

```
.claude-plugin/marketplace.json   the marketplace: lists every plugin
plugins/<plugin>/                 one folder per plugin
  .claude-plugin/plugin.json      Claude Code manifest
  skills/<skill>/SKILL.md         the skills
  shared/, scripts/               optional: copied into each skill by tools/sync.py
tools/sync.py                     syncs shared files into skills, builds dist/*.zip
tools/check_skills.py             checks every skill's frontmatter and links
```

## Adding a skill or plugin

- New skill: `plugins/<plugin>/skills/<skill-name>/SKILL.md` with `name` (same as the folder) and a `description` that says what it does and when to use it.
- New plugin: `plugins/<name>/.claude-plugin/plugin.json`, then add it to `.claude-plugin/marketplace.json`.
- Files several skills need: put them in the plugin's `shared/` or `scripts/` and run `python3 tools/sync.py`. Never edit the generated copies (they contain `_GENERATED.md`).
- Check before pushing: `python3 tools/sync.py`, `python3 tools/check_skills.py`, `claude plugin validate .` and `claude plugin validate plugins/<plugin>`. CI (`.github/workflows/check.yml`) runs the first two and the plugin tests on every PR.

## Release

Bump `version` in the changed plugins' `plugin.json` files (both the `.claude-plugin/` one and the portable one, where present) and push a tag (`git tag v1.0.0 && git push --tags`). `.github/workflows/release.yml` builds the zips and attaches them to a GitHub release. Claude Code users get the update with `/plugin marketplace update`.
