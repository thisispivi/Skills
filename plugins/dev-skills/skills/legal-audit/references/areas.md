# Areas

Use only the ones the applicability table selects. The entries are where to look, not a statement of current law: open the source and check dates, thresholds and exemptions each time.

| Area | Look for in the project | Official starting point |
|---|---|---|
| Personal data (GDPR) | purpose, basis, minimisation, retention, rights, processors, transfers, breach process | [EUR-Lex 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [EDPB](https://www.edpb.europa.eu/), national authority ([Garante](https://www.garanteprivacy.it/) for Italy) |
| Cookies and trackers | storage before choice, refuse as easy as accept, choice remembered and revocable, no banner needed when only strictly necessary storage exists | national authority guidance, ePrivacy Directive |
| Transfers outside the EU | vendor country, mechanism the vendor declares | EDPB, European Commission |
| Consumer contracts | trader identity, price before order, withdrawal, order button, renewal and cancellation | national consumer code, [Your Europe](https://europa.eu/youreurope/) |
| Physical goods | product safety information and responsible person, legal guarantee notice, packaging registration per country, VAT by destination (accountant) | European Commission, national registers |
| Newsletter and marketing | separate opt-in, proof of it, unsubscribe in every message | national authority |
| Digital Services Act | user content or marketplace: contact point, reporting, reasons for removal; size exemptions | European Commission |
| AI Act | role (provider or deployer), prohibited uses, transparency for chatbots and generated media, phased dates | European Commission AI Office |
| Accessibility | consumer services covered by the European Accessibility Act, micro-enterprise exemption, statement | national law and authority |
| Cyber Resilience Act | products with digital elements placed on the market, reporting dates, open-source treatment | European Commission |
| Minors | age of digital consent by country, profiling and ads | national authority |
| Outside the EU | only for countries really targeted | that country's regulator |

## Licenses

- Project license present and matching the manifest and README.
- Dependencies that reach users: license of each, copyleft and network-copyleft terms, missing or custom licenses. Use the ecosystem's license lister on installed packages and check odd ones by hand.
- Fonts, icons, images, sounds, datasets, models and copied code: source, license, attribution, redistribution. "Found online" is a gap.
- Names, logos and covers owned by others: source terms and trademark questions go to the lawyer.
- Terms of APIs and sites the app reads from: caching, attribution, automated access.

## Common mistakes to test

- analytics, embedded video, remote fonts or error reporting contacting a third party before the choice;
- a banner that records "refuse" but loads the same scripts;
- deletion that leaves uploads, sessions, mail lists or shared pages;
- full IP addresses, emails or free text in logs with no retention;
- a policy copied from another product, naming services this one does not use.
