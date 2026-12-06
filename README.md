# travel-skills

Agent skills that find and plan trips with **real, sourced prices**, for Claude and ChatGPT (and any tool that supports the open [Agent Skills](https://agentskills.io) format).

Works from **any city, to any destination, with any airline or operator**. You ask; the skill interviews you (budget, dates, layovers, stays, interests…), **finds** options on Skyscanner and Google Flights, **confirms** every price on the airline's, bus company's or booking platform's own page, and returns a travel dossier as an **interactive page**, a **PDF**, or a lightweight **Markdown** file.

| Skill | Use it when | What you get |
|---|---|---|
| `trip-explore` | "Where can I go from my city on these dates?" | A wide scan of everything reachable (direct, self-transfer layovers, flight + bus/train), a shortlist with real prices, then a full plan for the places you pick |
| `trip-plan` | "Plan my trip to X" | Flights or flight + ground options, stays from Booking / Hostelworld / Airbnb, local transport, sights, day-by-day schedule, budget, what to book and when |
| `trip-dossier` | "Make it a PDF / give me the Markdown" | The output in any of the three formats, re-rendered from the saved research without searching again |

See an example of the data the dossier is built from: [`trip.example.json`](skills/trip-dossier/assets/trip.example.json) (a flight to Venice, then a bus to Ljubljana, 5 nights).

## What makes it different

- **Find on Skyscanner, confirm on the airline — any airline.** Meta-search finds the combinations across all airlines (self-transfers included). Each leg is then checked on the operating airline's own site with one generic routine (find the official site, open its search or fare calendar, read the fare cards with a reader that works in any language and currency). No airline needs a special script; a few optional shortcuts exist. In testing the airline was often cheaper: a 4-flight self-transfer was 138 € on Skyscanner and 121.17 € on the airline's site.
- **When an airline's site can't be used, you're told.** Captcha you can't solve now, bot protection, login wall, not on sale yet: the skill keeps the meta-search price as final — the price sold by the airline itself on Google Flights first, then Skyscanner — labels where it was read, prints the reason next to it, and lists every such price in its final reply.
- **Captchas stay human.** When Skyscanner or an airline asks "are you a person?", the skill stops and asks you to solve it in the browser, then continues. It never solves or bypasses one.
- **Numbers you can book on.** Bookable prices are read on the page where you can book them, for your exact dates and travellers — never "typical" prices. Every number has a source, a type (official, platform, press, guide, estimate) and a read time. Anything that couldn't be verified says so. Totals are computed in code.
- **Creative connections, on your terms.** Direct only, one stop, Skyscanner-style self-transfers with long or overnight layovers, or a direct flight + bus/train. Default rule: either a connecting flight *or* flight + ground transport, never both.
- **Asks once.** A traveller profile (home airports, bags, stay rules, countries already visited) skips half the questions next time.
- **Pick your token budget.** Markdown output skips photos and maps; the interactive page has everything.

## Install

### Claude

- **Claude Code**: `/plugin marketplace add thisispivi/Skills` then `/plugin install travel-skills@travel-skills`.
- **Claude apps (claude.ai, desktop, mobile)**: download the zips from the [latest release](https://github.com/thisispivi/Skills/releases/latest) (or build them with `python3 tools/sync.py --zip`) and upload each one as a custom skill in Claude's skills settings.

### ChatGPT and Codex

- **Codex CLI / IDE**: copy the folders in `skills/` to `~/.agents/skills/` (or to `.agents/skills/` in a repository).
- **ChatGPT desktop app (personal plugin)**: copy this repository to a folder, add an entry pointing to it in `~/.agents/plugins/marketplace.json`, restart the app. The root `plugin.json` is the plugin manifest; skills are discovered from `skills/`.
- **ChatGPT on web and mobile**: skills there come from plugins in the plugin directory; this plugin will be submitted once it's stable.

### What the skills need from the platform

They work best with a **browser tool** (most airline and booking pages need a real page) and a **code tool** (scripts for pairing flights, totals, rendering). Without a browser they still run, but prices come from web search and are clearly marked as unverified. Instructions are written tool-neutrally: "ask with a multiple-choice tool if available, otherwise in text", and so on.

For PDF output: `pip install playwright && playwright install chromium`.

## Also in this marketplace

[`dev-skills`](plugins/dev-skills/README.md): engineering workflow skills (git delivery, code quality audit and refactor, runtime validation, dependencies, security audit, docs, UX, repository setup). Install with `/plugin install dev-skills@travel-skills`.

## Repository layout

```
plugin.json                 portable plugin manifest (ChatGPT / Codex / agent-plugins)
.claude-plugin/             Claude Code plugin + marketplace manifests
shared/                     ← edit here: interview, sources, verification, outputs, profile
scripts/                    ← edit here: pair_legs, budget, render, route_map, html_to_pdf
skills/trip-*/              SKILL.md + agents/openai.yaml (+ generated references/, scripts/, assets/)
tools/sync.py               copies shared/ and scripts/ into every skill, builds dist/*.zip
```

To publish the upload zips, bump `version` in both `plugin.json` files and push a tag (`git tag v0.3.1 && git push --tags`); `.github/workflows/release.yml` builds and attaches them.

Skills can't reliably read each other's files on every platform, so each skill carries its own copy of the shared files. **Edit `shared/` and `scripts/`, then run `python3 tools/sync.py --zip`.** Never edit the generated copies.

## Scripts

| Script | Does |
|---|---|
| `browser/*.js` | Tested snippets, all generic: Skyscanner, Google Flights results and booking options (who sells it, airline vs agency, flight numbers), a fare reader for **any** operator's results page, Wikipedia route lists, Booking, Hostelworld, Airbnb. `browser/accelerators/` has optional shortcuts for Ryanair, easyJet, Wizz Air and FlixBus (see `scripts/browser/README.md`) |
| `check_trip.py trip.json` | Checks a trip before delivery: broken sources, dates, currencies, research-stage 🔎 prices left in, meta-search prices without a reason, tight connections, stale prices; lists every price taken from a meta-search |
| `pair_legs.py legs.json rules.json` | Pairs one-way legs (from any source) into self-transfer round trips; filters by layover, window, full days, excluded countries; ranks by price |
| `budget.py budget.json` | Totals per person and per group with dated exchange rates |
| `render.py trip.json --format html\|md --out …` | Renders the dossier; languages: en, it, es, fr, de, pt (add more in `TXT`) |
| `route_map.py countries.json spec.json map.svg` | Inline SVG map from Natural Earth shapes (`npm pack world-atlas@2.0.2`) |
| `html_to_pdf.py index.html trip.pdf` | Prints the page to PDF with every proposal expanded |

## Honest limits

- Prices change: the dossier shows when each one was read. Check limited offers again before paying.
- Separate tickets and flight + bus combos have no protection if a delay makes you miss the next leg; the skills flag tight connections, but the risk is yours.
- Site endpoints and selectors can break when sites change (all were tested on 2026-11-27); the fallback is always reading the page, and the snippets are easy to fix.
- Some airline sites block automated browsing or show captchas. The skills never work around protections: they ask you to solve captchas, and otherwise fall back to the meta-search price and tell you.
- Filling an airline's search form is the slowest step; the skills time-box it (~2 tries per airline) so one stubborn site doesn't stall the whole search.
- The skills never book or pay for anything.

## Contributing

Issues and PRs welcome — especially new optional accelerators for operators people search often, more languages for `render.py`.

## License

MIT
