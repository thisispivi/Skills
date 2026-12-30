---
name: legal-audit
description: Read-only privacy and legal readiness check of an app or site against what its code really does - decides which rules apply first (a personal tool is not a paid service), maps personal data, vendors and transfers, finds cookies and trackers that start before consent, compares privacy policy, cookie notice and terms with the code, checks export and deletion, licenses of dependencies, fonts and images, subscriptions, newsletters, accessibility, AI and platform duties, from official sources dated that day. Produces a dossier with open questions for a qualified lawyer, who gives the final confirmation, plus technical issues for solver. Never certifies compliance, invents company facts or publishes legal text. Use for "GDPR check", "cookie banner", "privacy policy", "is my site legal", "license check". Not for vulnerabilities (use security-audit).
argument-hint: "[countries, audience or area]"
---

# Legal readiness (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md), [references/specialists.md](references/specialists.md). Areas: [references/areas.md](references/areas.md).

**Reads** code, config, documents, the app running locally, official sources. **Changes** nothing. **Creates** issues only after approval. **Next** a qualified lawyer reviews the dossier; `/dev-skills:solver` implements the technical part.

This is preparation, not legal advice. Say so once at the top of the dossier, then be concrete.

Arguments: `$ARGUMENTS`

## 1. What applies

Start from config `project_kind`: `personal` answers who uses it, so ask only for what is left. Ask in one batch only what the repository cannot answer: who operates it (person or company, country), who uses it and where, is it public, free, paid or funded by ads, users under 18, special data (health, beliefs, biometrics, precise location), size of the company if relevant.

Build the applicability table: rule → applies, does not apply, or ask the lawyer → the fact that decides it → official source and date. A tool used only by its owner or household usually stops here with a short answer. Do not list duties that do not apply as gaps.

## 2. What the code does

Trace from code, not from the policy:

- each personal data field: collected where, purpose, stored where, kept how long, who can see it, how it is exported and deleted, copies in logs, backups, mail, analytics and error reports;
- each outside service the server or the browser contacts, including fonts, maps, embedded video, captchas and model providers: data sent, country, role;
- each cookie, local storage key and tracker: name, purpose, lifetime, and whether it is written before a choice. With a local app, load the first page in a fresh browser profile, make no choice, and record storage and requests; then refuse and check again. No browser → mark it unverified.

## 3. Compare

Documents against code, both ways: things done but not declared, things declared but not done, features removed long ago. Then areas.md for the rules that apply. Every legal statement has an official source (law text, regulator, court) opened today, with article and date. A blog is never the only source. Rules and dates change: never answer from memory.

## 4. Dossier

Under the report folder, no personal data inside:

1. summary: what applies, top gaps, what to do before publishing;
2. applicability table;
3. data map and vendor table;
4. cookie and storage table with the before-consent result;
5. gaps: evidence, rule, source, risk, proposed technical fix, or question for the lawyer;
6. license table;
7. questions for the lawyer, each with the facts already collected;
8. missing owner facts, shown as `[TO CONFIRM]`.

Finding IDs `LA-<area>-<slug>`. A finding is confirmed only for the technical fact (this cookie is written before consent). Its legal effect stays "for legal review".

Drafts of notices or policies only when asked, marked draft, with placeholders for unknown facts. Never invent a legal basis, retention period, address, or certification.

## 5. Handoff

Technical gaps (load a tracker only after consent, export, deletion, a real "refuse" button) become issues per audit.md. Text and legal choices stay owner and lawyer steps. Never say "compliant".
