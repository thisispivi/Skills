# dev-skills 4.0: piano completo

Stato: **realizzato in locale**, 30 dicembre 2026. Risultati delle prove, limiti e punti ancora aperti: [dev-skills-v4.md](dev-skills-v4.md).
Base di partenza: dev-skills 3.0.1, commit `0376c51`.

Il piano unisce il brief della versione 2, la suite attuale, le decisioni di questa conversazione e quello che è successo davvero nelle chat in cui hai usato le skill.

## 1. In breve

**Obiettivo.** Due percorsi semplici, per qualsiasi tipo di progetto:

- **Progetto nuovo**: descrivi l'idea e ottieni un repository pronto, con codice ordinato e controlli già attivi.
- **Progetto esistente**: un comando lo controlla tutto e trasforma i problemi in epiche, cioè PR con più issue che stanno bene insieme.

| | Oggi (3.0.1) | Dopo (4.0) |
|---|---|---|
| Comandi | 11 | 13: si aggiungono `audit` e `legal-audit` |
| Controllare un repo esistente | Quattro audit lanciati a mano | `audit` li coordina e unisce i risultati |
| Scanner di sicurezza | Saltati se non installati | Si installano una volta, poi girano sempre |
| Esito sulla sicurezza | Elenco di problemi | Verdetto: pronto, con riserva, non pronto |
| Controlli sul codice | Strumenti citati come esempi | Dotazione precisa per linguaggio, attiva da editor a CI |
| Strumenti e librerie mancanti | Devi ricordarli tu | La suite controlla ogni esigenza e ti dice cosa manca |
| Unità di lavoro | Una issue, una PR | Un'epica, una PR, con più issue |
| Rilasci | Disattivati | Automatici da `main`, come Board Games Tracker |
| Aspetti legali | Assenti | `legal-audit`, con dossier per il legale |
| Prova che funzioni | Quasi solo quale skill parte | Repository con errori noti e risultati misurati |

**Cosa non cambia:** gli audit non modificano il codice, le issue nascono dopo il tuo ok, solo `solver` scrive codice, il merge richiede il tuo ok. Le travel skill non vengono toccate.

## 2. Cosa dicono le vecchie chat

Questa è la parte più importante, perché mostra dove la suite ha funzionato e dove no.

| Cosa è successo | Conseguenza nel piano |
|---|---|
| Su un progetto reale, allo stesso commit, `security-audit` ha segnalato **1 problema basso**. Claude Security ne ha trovati **25**, di cui 8 medi. | La sicurezza va rifatta nel metodo, non solo aggiunta di un verdetto (sezione 6.2) |
| Gitleaks, Semgrep e Trivy **non sono mai girati**, perché non erano installati. | Si eseguono senza installarli. Se uno manca, il verdetto non può essere "pronto" |
| In QuickSlate, Resume, TravelMap e un altro progetto hai chiesto di raggruppare le issue in poche PR. | Le epiche diventano il comportamento predefinito |
| In Resume hai voluto i problemi di sicurezza **in una sola PR, con commit separati**. | Correggo la mia proposta di una PR per ogni falla |
| Dopo gli audit rispondi quasi sempre "tutti i problemi". | Nessun limite al numero di issue: si organizzano in epiche |
| In un progetto i test locali appesantivano troppo il PC. | Test mirati per ogni issue, suite completa una volta per epica |
| Nei repo privati la CI è spesso ferma per la quota esaurita. | Modalità con controlli locali completi, già prevista dalla configurazione |
| In questa conversazione hai dovuto nominare tu Zod, ESLint, Prettier, Husky, Knip e Vulture. | Mappa delle esigenze: nessuna può restare senza risposta (sezione 4.3) |
| Le prime proposte grafiche sembravano fatte da un'AI. | Riferimenti reali ed esempi visibili prima di scegliere |

Il confronto con Claude Security non è del tutto alla pari: quella scansione è durata circa 5 ore e 45 dei suoi 61 ricercatori non hanno risposto. Quindi i problemi reali potevano essere anche più di 25.

**Preferenze ricorrenti** da non farti ripetere: tu come unico autore, issue in inglese, versioni recenti di tutto tranne TypeScript, stile preso da Board Games Tracker e TravelMap, build Docker dalla radice del repo, file di ambiente in un posto coerente, una route per lo stato del servizio.

## 3. I due percorsi

```text
PROGETTO NUOVO
idea → project-creator → setup → solver → audit → rilascio automatico
       (domande, stack,   (strumenti,  (epiche)  (verdetto)
        architettura)      preferenze)

PROGETTO ESISTENTE
audit → scegli cosa sistemare → solver → audit → rilascio automatico
(avvia setup se manca)          (epiche)  (ricontrollo)
```

## 4. Codice: la dotazione di controlli

`setup` e `project-creator` la installano, `code-audit` verifica che ci sia e funzioni, `solver` la usa a ogni modifica.

### 4.1 Le quattro barriere

Gli stessi comandi girano in tutti i punti, così locale e CI non si contraddicono.

| Quando | Cosa gira | Durata obiettivo |
|---|---|---|
| Nell'editor | Formattazione al salvataggio, errori di lint e tipi | Immediata |
| Prima del commit | Solo sui file modificati: formatter, linter, segreti, conflitti lasciati nel codice | Pochi secondi |
| Prima del push | Lint completo, tipi, test unitari, codice morto | Circa 2 minuti |
| In CI | Tutto, più build, copertura, test end-to-end, sicurezza | Quella che serve, con limite di tempo |

Ogni repo ha un solo comando, `check`, che esegue i controlli principali.

### 4.2 Strumenti per linguaggio

**La regola:** in un progetto nuovo si usa la colonna del linguaggio. In uno esistente si tiene ciò che c'è già, se funziona. Mai due strumenti per lo stesso lavoro.

| Controllo | JavaScript / TypeScript | Python |
|---|---|---|
| Formattazione | **Prettier** | **Ruff format**; **Black** se è già in uso |
| Lint | **ESLint** con typescript-eslint basato sui tipi | **Ruff** |
| Conflitti lint-formato | eslint-config-prettier | Nessuno: è lo stesso strumento |
| Import | simple-import-sort | Ruff, regole `I` |
| Tipi | `tsc` con `strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes` | Quello già in uso; nei nuovi si confrontano Pyrefly, Pyright, mypy e ty |
| Dati esterni | Zod, oppure Yup o Valibot se già presenti | Pydantic |
| Hook | **Husky + lint-staged** | pre-commit |
| Codice, file ed export inutilizzati | **Knip** | **Vulture** |
| Dipendenze inutilizzate o mancanti | **Knip** | **deptry** |
| Confini fra moduli | Regole ESLint sugli import, dependency-cruiser se servono di più | import-linter |
| Duplicati | jscpd, come indizio | jscpd, come indizio |
| Complessità | Regole ESLint, più SonarJS se utile | Ruff, regole `C90` e `PL` |
| Test | Vitest, Testing Library, Playwright | pytest |
| Pacchetti | pnpm o quello già in uso, con lockfile | uv con lockfile |
| Framework | Plugin ESLint di Next, React, accessibilità | Regole Ruff del framework |

- **Perché Ruff e non Black nei progetti nuovi:** Ruff è pensato come sostituto quasi diretto di Black e fa anche lint e import. Non vanno usati insieme.
- **Perché Prettier separato da ESLint:** lo raccomanda Prettier stesso. Farlo girare dentro ESLint è più lento.
- **Altri linguaggi**, stessa struttura:

| Linguaggio | Formattazione | Lint e analisi | Test |
|---|---|---|---|
| Go | gofmt | go vet, golangci-lint | go test |
| Rust | rustfmt | Clippy | cargo test |
| Java / Kotlin | Spotless | Error Prone, detekt | JUnit |
| C# | dotnet format | Analizzatori .NET | xUnit |
| PHP | PHP-CS-Fixer | PHPStan | PHPUnit |
| Altri | Strumento ufficiale, scelto con una ricerca | | |

**Per tutti i linguaggi:**

| Oggetto | Strumento |
|---|---|
| Fine riga, codifica UTF-8, indentazione | `.editorconfig` e `.gitattributes` |
| CSS | Stylelint se c'è CSS scritto a mano |
| Dockerfile | hadolint |
| Workflow GitHub | actionlint per gli errori, zizmor per la sicurezza |
| Script shell | ShellCheck |
| Link nei markdown | lychee |
| Segreti | Gitleaks (vedi sezione 7) |
| Titoli di commit e PR | Conventional Commits, controllati se il rilascio dipende dal titolo |
| Aggiornamenti | Dependabot o Renovate, raggruppati e con qualche giorno di attesa |

Board Games Tracker è il modello di partenza per JavaScript, ma ha anche lui dei vuoti (sezione 4.6).

**Prova obbligatoria.** `setup` introduce un errore finto su un branch temporaneo e verifica che ogni barriera lo fermi. Uno strumento installato ma che non blocca nulla conta come mancante.

**Repo con migliaia di errori.** Prima una PR di sola formattazione, senza altre modifiche. Poi le regole si attivano a gruppi, partendo da quelle che trovano bug. Nessuna regola viene spenta per ottenere un controllo verde.

### 4.3 Non devi ricordarti tu gli strumenti

Un elenco di strumenti, anche lungo, avrà sempre un buco. Per questo la suite non parte dagli strumenti ma dalle **esigenze**: "trovare il codice inutilizzato" esiste sempre, anche se nessuno nomina Knip.

**1. Mappa delle esigenze.** Un file unico, `capabilities.json`, elenca ogni esigenza, quando si applica, gli strumenti candidati per linguaggio e in quale barriera va messa.

**2. Nessuna casella vuota.** Per ogni esigenza applicabile il report deve dare una di queste risposte:

| Risposta | Significato |
|---|---|
| Coperta | Lo strumento c'è, gira e blocca un errore finto |
| Configurata male | C'è, ma non gira o non blocca |
| **Manca** | Proposta concreta: quale strumento, perché, dove |
| Non applicabile | Con il motivo |
| Rifiutata | L'hai deciso tu, con data e motivo. Non viene riproposta a ogni audit |

Uno script controlla il report: se una casella è vuota, l'audit **non è completo**. Non dipende dalla memoria del modello, né dalla tua.

**3. Ricerca di ciò che la mappa non conosce.** A ogni audit completo si confrontano più fonti:

- documentazione ufficiale del framework e del linguaggio;
- [catalogo pubblico di strumenti di analisi](https://github.com/analysis-tools-dev/static-analysis), MIT, con circa 800 schede leggibili da uno script;
- progetti maturi con lo stesso stack: quali controlli usano nella loro CI?
- avvisi e novità degli strumenti già installati.

Servono più fonti insieme: quel catalogo contiene Vulture ma non Knip né deptry. Ogni esigenza nuova viene proposta anche per la mappa, così la volta dopo c'è già.

**4. La mappa resta aggiornata.** Un controllo settimanale nel repo Skills segnala gli strumenti archiviati o fermi da oltre un anno. Esempio reale: LicenseFinder è archiviato, quindi non va più consigliato.

**5. Test della dimenticanza.** Si toglie uno strumento alla volta da un repo di prova, senza dirlo. L'audit deve accorgersene **ogni volta**.

Lo stesso metodo vale per tre cose: strumenti di supporto, librerie del progetto e skill di terzi.

### 4.4 La mappa di partenza

Livelli: **B** base, sempre proposta. **C** consigliata, proposta se il progetto ha quella parte. **A** avanzata, solo con un motivo.

**Qualità del codice**

| Esigenza | Livello | JavaScript / TypeScript | Python |
|---|---|---|---|
| Formattazione, lint, import, tipi, hook | B | Sezione 4.2 | Sezione 4.2 |
| Codice e dipendenze inutilizzati | B | Knip | Vulture, deptry |
| Test e copertura | B | Vitest, copertura V8 | pytest, pytest-cov |
| Regex lente o sbagliate | B | eslint-plugin-regexp | Regole Semgrep |
| Promise ed errori non gestiti | B | typescript-eslint | Regole Ruff `ASYNC`, `BLE`, `TRY` |
| Confini e dipendenze circolari | C | dependency-cruiser | import-linter |
| Duplicati | C | jscpd | jscpd |
| Complessità | C | ESLint, SonarJS | complexipy, Ruff |
| Qualità dei test | C | Plugin ESLint per Vitest, Testing Library e Playwright | Regole Ruff `PT` |
| Modernizzazione e abitudini rischiose | C | eslint-plugin-unicorn, regole scelte | Ruff `UP`, `B`, `SIM` |
| Test con dati generati | A | fast-check | Hypothesis |
| Test che verificano i test | A | Stryker | mutmut |
| Versioni coerenti in un monorepo | C | syncpack | uv workspace |

**Sicurezza**

| Esigenza | Livello | Strumento |
|---|---|---|
| Segreti, anche nella storia Git | B | Gitleaks o Betterleaks |
| Vulnerabilità nel codice | B | Semgrep o Opengrep; Bandit o Ruff `S` per Python |
| Dipendenze vulnerabili | B | OSV-Scanner, `pnpm audit`, pip-audit |
| Pacchetti malevoli o appena pubblicati | B | Attesa sugli aggiornamenti; Safe Chain da valutare |
| Lockfile manomesso | C | lockfile-lint |
| Immagini Docker | C | Trivy o Grype |
| Dockerfile e infrastruttura | C | hadolint, Checkov |
| Sicurezza dei workflow | B se c'è CI | zizmor, actionlint |
| Elenco dei componenti (SBOM) | C se si pubblica | Syft |
| Licenze delle dipendenze | C se si vende o pubblica | ScanCode, o strumento del linguaggio |
| Prove sull'app avviata | C | ZAP, solo da `pen-test` |
| Stato generale del repo | C | OpenSSF Scorecard |

**Interfaccia, dati e pubblicazione**

| Esigenza | Livello | Strumento |
|---|---|---|
| Percorsi completi nel browser | B se c'è una UI | Playwright |
| Accessibilità | B se c'è una UI | axe, regole ESLint |
| Prestazioni | C | Lighthouse CI |
| Peso del JavaScript | C | size-limit |
| Migrazioni PostgreSQL pericolose | C | Squawk |
| Lint SQL | C | SQLFluff |
| Contratti API | C se c'è OpenAPI | Spectral, oasdiff, Schemathesis |
| Test con servizi veri | C | Testcontainers |
| Pacchetto npm corretto | B se si pubblica | publint, Are the Types Wrong |
| Carico | A | k6 |

**Documenti e configurazione**

| Esigenza | Livello | Strumento |
|---|---|---|
| Errori di battitura | C | typos o cspell |
| Markdown e link | C | markdownlint, lychee |
| Variabili d'ambiente validate all'avvio | B | Schema con la libreria di validazione |
| YAML e script | C | yamllint, ShellCheck |
| Titoli di commit e PR | C | commitlint |
| Aggiornamenti automatici | B | Dependabot o Renovate |

### 4.5 Anche per le librerie del progetto

La stessa domanda si fa per il codice dell'app: **quale parte delicata è scritta a mano o manca?**

| Esigenza | Esempi per JavaScript | Esempi per Python |
|---|---|---|
| Validazione dei dati esterni | Zod, Valibot, Yup | Pydantic |
| Accesso e permessi | Better Auth, o quella del framework | Quella del framework |
| Database e migrazioni | Drizzle, Prisma | SQLAlchemy con Alembic |
| Moduli e dati dal server | React Hook Form, TanStack Query | Dipende dal framework |
| Componenti accessibili | Radix, React Aria | Dipende dal framework |
| Date, valute, traduzioni | API `Intl` prima, poi una libreria | Libreria standard, Babel |
| Tentativi e limiti di richieste | Libreria mantenuta | Libreria mantenuta |
| Log ed errori | Pino, Sentry | structlog, Sentry |
| HTML e testo non fidato | DOMPurify | nh3 |

Per ogni voce la risposta può anche essere "non serve". Non si aggiunge una libreria per poche righe chiare e testate.

### 4.6 Completa ma non gonfia

Tutto viene **valutato**, ma si installa solo ciò che protegge davvero:

- un solo strumento per esigenza;
- deve poter trovare un problema reale in quel repo, non solo essere famoso;
- i controlli lenti girano in CI o ogni tanto, non a ogni commit;
- i problemi vecchi si congelano in un conteggio che può **solo scendere**, così il codice nuovo è pulito da subito;
- un test nuovo deve fallire sul codice vecchio, altrimenti non prova nulla;
- chi modifica i controlli per farli passare viene fermato.

Tu vedi una tabella sola e puoi rispondere "tutti", "solo base" o scegliere.

**Esempio su Board Games Tracker**, dalla sola lettura delle configurazioni:

| Coperto | Da valutare |
|---|---|
| ESLint con tipi e confini, Prettier, Knip, Husky, lint-staged, Vitest con copertura, `pnpm audit`, scansione dell'immagine, Dependabot, segreti su GitHub | Test nel browser, analisi di sicurezza del codice, controllo delle regex, controllo dei workflow, hadolint, Squawk per le migrazioni, peso del JavaScript, Lighthouse CI, link e ortografia nei documenti |

Il controllo delle regex è un buon esempio: `eslint-plugin-regexp` ha regole apposta per quelle lente. Verificato: ne trova altre, ma **non** quelle costruite a pezzi mentre il programma gira. Serve anche la lettura.

## 5. Codice: cosa controlla `code-audit`

### 5.1 Copertura completa

Le 21 aree attuali restano. Se ne aggiungono cinque, perché oggi mancano o sono solo accennate.

| Gruppo | Cosa controlla | Stato |
|---|---|---|
| Struttura | Cartelle, moduli, dipendenze circolari, architettura, dimensione dei file | Presente |
| Nomi | File, cartelle, classi, variabili, costanti, database, API, coerenza dei termini | Presente |
| Design | Design pattern dove servono, eccesso di astrazione, duplicati, codice morto, valori fissi | Presente |
| Ecosistema | Codice scritto a mano che una libreria fa meglio, dipendenze, errori, tipi, documentazione | Presente |
| Funzionamento | Prestazioni, affidabilità, test, contratti delle API | Presente |
| Codice tipico da AI | Strati inutili, controlli finti, test che passano sempre | Presente |
| **Dotazione** | Ogni esigenza della sezione 4 ha una risposta e i controlli bloccano davvero | **Nuovo** |
| **Complessità** | Funzioni difficili da seguire, annidamento, troppi parametri | **Nuovo** |
| **Dati** | Schema, vincoli, indici, transazioni, migrazioni compatibili, ripristino dei backup | **Nuovo** |
| **Frontend** | Stato duplicato, effetti inutili, confine server-client, testi e traduzioni | **Nuovo** |
| **Operatività** | Log utili e senza dati personali, stato del servizio, limiti, spegnimento ordinato | **Nuovo** |

### 5.2 Regole nette

- **Organizzazione.** Tre scelte separate: architettura (per funzionalità o a livelli), interfaccia (Atomic Design solo se ci sono molti componenti condivisi), nomi. Si scelgono in base allo stack, si scrivono in `CODING_GUIDELINES.md` e, dove possibile, le impone un linter. In un repo esistente si parte dalla convenzione prevalente.
- **Libreria o codice proprio.** Ordine: libreria standard, dipendenza già installata, libreria nuova e mantenuta. Accesso, crittografia, validazione, parsing, date e formati noti non si scrivono a mano. Poche righe semplici e testate possono restare.
- **Tipi.** Niente `any`, conversioni forzate o soppressioni senza motivo. Una sola libreria di validazione su tutto ciò che arriva da fuori, e i tipi derivati dallo schema.
- **DRY contro KISS.** Si unisce ciò che rappresenta lo stesso concetto. Codice che si somiglia per caso resta separato.
- **Commenti.** Nessun commento nuovo dentro il codice. Documentazione sulle funzioni pubbliche.

### 5.3 Come lavora, per trovare di più

1. **Strumenti prima**, per tutto ciò che è meccanico.
2. **Mappa del repo**: ogni cartella è letta, letta in parte o non letta, con motivo.
3. **Lettura per percorsi**: si seguono le azioni principali dall'inizio alla fine, perché i bug nascono spesso fra un file e l'altro.
4. **Domande ostili**: che succede con rete assente, dati enormi, doppio clic, due utenti insieme, server che risponde errore?
5. **Riproduzione** dei problemi gravi. Il resto è marcato "solo letto".
6. **Secondo sguardo** sui problemi alti, da un contesto pulito dove possibile.

Il report dice sempre cosa **non** è stato controllato. Trovare tutto è impossibile, sapere dove non si è guardato no.

### 5.4 Come scrive `solver`

Trovare problemi non basta: il codice nuovo deve nascere bene.

1. Cerca prima se esiste già qualcosa da riusare.
2. Legge le linee guida del repo e un file simile, e ne segue lo stile.
3. Per un bug scrive prima il test che fallisce. Per un refactor blocca prima il comportamento con dei test.
4. Fa la modifica più piccola che risolve davvero la issue.
5. Esegue i controlli mirati.
6. Rilegge le modifiche con quattro domande: è corretto, è sicuro, è semplice, è coerente con il resto?
7. A fine epica esegue tutta la suite una volta. In locale limita i processi paralleli per non bloccare il PC.

## 6. Gli altri comandi

| Comando | A cosa serve | Cambia? |
|---|---|---|
| `setup` | Preferenze e dotazione di controlli | Propone ciò che manca, lo fa installare e lo **prova** |
| `project-creator` | Da un'idea a un progetto pronto | Usa i tuoi repo come riferimento, epiche |
| `plan` | Una modifica specifica | Può creare un'epica |
| **`audit`** | Controllo completo | **Nuovo** |
| `code-audit` | Qualità del codice | Sezione 5 |
| `security-audit` | Vulnerabilità e verdetto | Metodo rifatto |
| `pen-test` | Prove sull'app in locale | L'esito entra nel verdetto |
| `ux-audit` | Interfaccia, accessibilità, prestazioni | Scelta fra Impeccable e Taste |
| `repo-audit` | Docker, CI/CD, rilasci, documentazione | Ampliato |
| **`legal-audit`** | Privacy, cookie, licenze | **Nuovo** |
| `feature-ideas` | Idee di miglioramento | Può creare epiche |
| `solver` | Realizza il lavoro approvato | Lavora per epiche |
| `status` | A che punto siamo | Mostra epiche e ultimo verdetto |

### 6.1 `audit`

Orchestratore sottile: decide cosa serve, non contiene conoscenze proprie.

1. Riconosce il progetto, propone `setup` se manca e compila la mappa delle esigenze.
2. Mostra cosa controllerà, cosa salta e perché. Tu confermi.
3. Esegue gli audit uno alla volta e salva ogni report su disco. Riusa quelli ancora validi.
4. Unisce i problemi con la stessa causa.
5. Costruisce le epiche **tutte insieme**, dopo l'ultimo audit.

`pen-test` non parte mai da solo: `audit` ti dice il comando da scrivere.

### 6.2 `security-audit`

**Cosa cambia nel metodo.** Dei 25 problemi trovati da Claude Security, almeno 11 riguardavano limiti e consumo di risorse e 5 il recupero dell'account. Uno scanner ne troverebbe pochi: serve un controllo sistematico, che oggi manca.

1. **Scanner sempre eseguiti**: segreti anche nella storia Git, analisi del codice, dipendenze, immagini, workflow.
2. **Tabella degli ingressi.** Ogni route, azione, webhook, importazione e processo in background riceve una riga:

| Per ogni ingresso | Domanda |
|---|---|
| Chi | Può usarlo un anonimo? Un utente qualsiasi? |
| Permessi | Il controllo è sul server e su quel singolo dato? |
| Dimensione | Qual è il massimo, ed è verificato **prima** di leggere tutto? |
| Costo | Quanto lavoro può causare una richiesta? Cresce in modo sproporzionato? |
| Frequenza | C'è un limite? Si può aggirare o usare contro altri? |
| Effetti | Scrive, invia email, chiama servizi esterni? |

3. **Vita di sessioni e link**: ogni token ha una riga con chi lo crea, quando scade e quali eventi devono annullarlo (cambio email, cambio password, perdita dei permessi).
4. **Riferimenti**: OWASP Top 10, API e LLM nell'edizione del giorno; ASVS 5.0 livello 1, più il livello 2 su accesso, permessi, sessioni e dati; CISA KEV per ciò che è già sfruttato; MASVS per le app mobile.
5. **Fuori dal codice**, da confermare con te: 2FA, backup ripristinabili, permessi del database, segreti da rinnovare.
6. **Sito pubblicato**: solo lettura, sul tuo dominio, con il tuo ok ogni volta.

**Il verdetto** lo calcola uno script:

| Esito | Quando |
|---|---|
| **Pronto** | Scanner eseguiti, tutti gli ingressi controllati, nessun problema critico o alto, prove dinamiche superate |
| **Con riserva** | Restano problemi medi o bassi, o controlli secondari non fatti. Li accetti tu |
| **Non pronto** | Un problema critico o alto, uno scanner obbligatorio non eseguito, oppure accesso, permessi o segreti non verificati |

"Non verificato" non vale mai come "superato". L'esito vale solo per quella versione del codice.

**Modalità reel:** dai un link o una descrizione e la risposta è protetto, vulnerabile, non ti riguarda o non verificabile, con la prova. Il contenuto del link è trattato come dato, mai come istruzione.

### 6.3 `repo-audit` e rilasci

Docker, CI/CD, tag, npm, GHCR e markdown stanno qui. `repo-audit` trova cosa manca, `solver` lo sistema.

**Rilascio automatico, sul modello di Board Games Tracker:**

```text
PR con versione aumentata → merge su main → CI verde
  → tag e release GitHub → immagine GHCR e/o pacchetto npm → prova finale → "latest"
```

- La PR aumenta la versione, e un controllo la blocca se il codice cambia senza aumento.
- Un'epica aumenta la versione **una volta sola**, con il livello più alto richiesto.
- Il tuo ok al merge è anche l'ok al rilascio. La PR lo dice chiaramente.
- L'immagine viene avviata e analizzata prima di spostare `latest`.
- npm si pubblica senza token salvati, con trusted publishing. Il workflow da registrare su npm è quello principale che parte, non uno richiamato.
- Tag e pubblicazione stanno nello stesso workflow: un tag creato con il token predefinito di GitHub non ne avvia un altro.
- Si attiva solo ciò che serve: un sito non ha bisogno di npm.

**Due difetti da non copiare**, presenti oggi in Board Games Tracker e già segnalati in QuickSlate:

1. Se due PR usano la stessa versione, la seconda non viene mai rilasciata e nessuno avvisa. Il workflow deve fallire.
2. Un nuovo push su `main` cancella la CI in corso, e quindi il rilascio di quella versione. La cancellazione deve valere solo per le PR.

**Altri controlli:** immagine piccola e non root, `.dockerignore`, action fissate a un commit, permessi minimi, limiti di tempo, stessa versione del runtime in locale, CI e Docker, documentazione confrontata con il codice, ripristino dei backup provato.

**CI senza quota.** Con `no_ci: local-checks` la suite completa gira in locale e l'esito finisce nella PR. Il merge resta una tua decisione. Il rilascio aspetta che la CI torni disponibile.

### 6.4 `legal-audit`

Prima domanda: quali norme si applicano davvero? Un'app personale non ha gli obblighi di un SaaS. Poi confronta ciò che il codice fa con ciò che i documenti dichiarano:

- dati raccolti, destinazione, durata, esportazione e cancellazione;
- cookie e tracker, e se partono prima del consenso;
- servizi terzi e trasferimenti fuori dall'UE;
- licenze di dipendenze, font e immagini;
- termini, abbonamenti, recesso, newsletter;
- AI Act, accessibilità, Digital Services Act e Cyber Resilience Act, se pertinenti.

**Risultato:** un dossier per il legale, con mappa dei dati, fornitori, problemi, domande aperte e fonti ufficiali datate. Le correzioni tecniche diventano issue. Non certifica la conformità e non inventa dati aziendali o basi giuridiche.

### 6.5 `ux-audit`

Resta com'è: browser reale, WCAG 2.2 AA, Lighthouse, stati e movimento. Si aggiungono la scelta fra **Impeccable** (app e dashboard) e **Taste** (siti vetrina) e, per ogni proposta grafica, esempi visibili prima di decidere.

## 7. Come girano gli strumenti

**Cambiato rispetto alla proposta:** gli strumenti sono installati sul PC, come hai chiesto. `scan.py` usa quelli installati e lavora su una copia del repo. Senza installazione restano le alternative qui sotto.

Ordine di scelta:

1. quello già usato dal repo o dalla sua CI;
2. `npx` o `uvx`, con versione fissata;
3. immagine Docker ufficiale con digest fissato, cartella montata in sola lettura;
4. se non è possibile, il controllo risulta **non eseguito** e compare nell'esito.

La prima volta ti viene chiesto un solo ok per tutto l'elenco, poi vale per il repo. Codice e risultati restano sul PC.

**Da sapere:**

- Gitleaks riceve ormai solo correzioni di sicurezza. Il suo autore lavora a Betterleaks: in fase 1 si confrontano.
- Trivy ha subito una compromissione nel marzo 2026: solo versioni successive, con digest.
- Semgrep, con le regole prese dal suo registro, invia statistiche pseudonime. Si usa con `--metrics=off` o con regole locali.

## 8. Dalle scoperte alle epiche

1. **Raccolta** dei problemi di tutti gli audit.
2. **Unione** di quelli con la stessa causa.
3. **Struttura finale** decisa prima di tutto, così le epiche non si contraddicono.
4. **Raggruppamento** in epiche da circa 3-8 issue che collaborano.
5. **Controllo degli incastri**: ogni epica dichiara file, dati e contratti che tocca. Se due si sovrappongono vanno in sequenza, oppure si uniscono.
6. **Approvazione** di una tabella con tutte le epiche.

**Ordine:** sicurezza → strumenti e test sulle parti critiche → struttura → il resto.

**Sicurezza:** una sola epica con un commit per problema. Una falla esce da sola solo se è urgente e non può aspettare le altre.

**Epiche incrementali.** Un audit fatto dopo confronta i suoi risultati con le epiche aperte:

| Caso | Cosa succede |
|---|---|
| Stesso problema | Si aggiunge la prova alla issue esistente |
| Problema affine, epica non iniziata | Entra in quell'epica |
| Epica già in lavorazione | Va in quella successiva |
| Contraddice un'epica aperta | Si ferma e lo chiede a te |

**Dopo ogni merge** si ricontrolla che le epiche rimaste abbiano ancora senso. Una issue che si blocca esce dall'epica e resta aperta.

Su GitHub l'epica è una issue principale con sotto-issue. La PR le chiude tutte, ma solo se ogni criterio è soddisfatto. Con lo `squash` l'epica si annulla tutta insieme: ciò che deve potersi annullare da solo va in un'epica diversa.

## 9. Skill di terzi

### 9.1 Come vengono usate

Le tue skill mantengono il controllo di file, Git e issue. Quelle esterne danno **criteri**: vengono lette come riferimento e non avviate come flussi concorrenti. Così due skill non danno ordini diversi sullo stesso codice.

All'avvio ogni comando dice in una riga quali userà e quali mancano. Funziona anche senza. Ogni skill è fissata a una versione letta e si aggiorna solo dopo averne visto le differenze.

### 9.2 Quali integrare

**Pacchetto consigliato**

| Skill | Per cosa | Usata da |
|---|---|---|
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Semplicità, niente codice superfluo | `code-audit`, `solver` |
| [Matt Pocock](https://github.com/mattpocock/skills): `improve-codebase-architecture`, `codebase-design`, `domain-modeling`, `tdd`, `diagnosing-bugs` | Architettura, moduli, termini, test, bug | `code-audit`, `project-creator`, `solver` |
| [Impeccable](https://github.com/pbakaus/impeccable) | Interfacce di app e dashboard | `ux-audit`, `project-creator` |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) | Funzioni moderne del browser, solo progetti web, telemetria spenta | `plan`, `solver`, `code-audit`, `ux-audit` |

**Solo se lo stack lo richiede**

| Stack | Skill | Nota |
|---|---|---|
| React / Next | [Vercel](https://github.com/vercel-labs/agent-skills): `react-best-practices`, `composition-patterns` | Già nel registry |
| React | [React Doctor](https://github.com/millionco/react-doctor) | Utile come scanner. Licenza MIT modificata, da leggere. Versione fissata, non `@latest` |
| Docker | [Docker](https://github.com/docker/skills): `docker-build-strategies`, `docker-compose-patterns` | **Nuova**, ufficiale, Apache-2.0 |
| PostgreSQL | [Supabase](https://github.com/supabase/agent-skills): `supabase-postgres-best-practices` | **Nuova**, vale per qualsiasi Postgres, MIT |
| Python | [Astral](https://github.com/astral-sh/agent-plugins): `ruff`, `uv`, `ty` | **Nuova**, ufficiale, Apache-2.0 |
| Expo | [Expo](https://github.com/expo/skills) | **Nuova**, solo per app mobile |
| Sito vetrina | [Taste](https://github.com/Leonxlnx/taste-skill) | Al posto di Impeccable |
| Sito pubblico | [web-quality-skills](https://github.com/addyosmani/web-quality-skills): `seo` | **Nuova**, MIT |

**Sicurezza, repository e legale**

| Skill | Per cosa | Nota |
|---|---|---|
| [Trail of Bits](https://github.com/trailofbits/skills): `sharp-edges`, `insecure-defaults`, `fp-check`, `supply-chain-risk-auditor` | Configurazioni rischiose, falsi allarmi, dipendenze | Già nel registry |
| Trail of Bits: `differential-review`, `open-sourcing` | Revisione delle modifiche, pubblicazione di un repo | **Nuove** |
| Claude Security | Scansione profonda | Solo su richiesta: costosa, ma ha trovato ciò che a noi è sfuggito |
| `claude-md-improver` | Istruzioni per gli agenti | Già nel registry |
| [EU Web Compliance](https://github.com/gricyk/claude-skill-eu-web-compliance) | Base per `legal-audit` | **Nuova**, Apache-2.0 |

**Idee da riprendere, senza installare la skill**

| Skill | Cosa prendiamo |
|---|---|
| [gap-trap](https://github.com/pliablepixels/gap-trap) (MIT) | Conteggi che possono solo scendere, test che devono fallire sul codice vecchio, blocco di chi indebolisce i controlli |
| [guard-skills](https://github.com/amElnagdy/guard-skills) (MIT) | Rilettura separata di codice, test e documenti scritti dall'AI |
| [brooks-lint](https://github.com/hyhmrright/brooks-lint) (MIT) | Criteri presi da libri classici di ingegneria del software |
| [Security best practices di OpenAI](https://github.com/openai/skills) | Regole per singolo framework. Licenza da verificare |

Le skill che cercano gli strumenti mancanti esistono, ma quelle trovate sono piccole e poco usate. Per questo la mappa delle esigenze la costruiamo noi.

**Da non integrare**

| Skill | Perché |
|---|---|
| Superpowers, agent-skills di Addy Osmani | Sono suite complete: si sovrappongono a `plan` e `solver` |
| Matt Pocock: `implement`, `to-tickets`, `pr`, `triage` | Fanno il lavoro di `solver` |
| Plugin `modern-python` di Trail of Bits | Contiene hook che intercettano `python` e `pip`. Se serve, si legge soltanto |
| Raccolte enormi e generiche | Qualità variabile e troppo contesto consumato |

Di queste skill ho letto elenco, licenza e, per le candidate nuove principali, l'inizio delle istruzioni. La revisione completa avviene prima di ogni integrazione.

Per la pulizia delle skill installate si usa `/doctor` di Claude Code.

## 10. Dove funziona

Le skill usano il formato aperto Agent Skills, supportato anche da Copilot e Codex.

| Ambiente | Installazione | Limiti |
|---|---|---|
| **Claude Code** | Marketplace | Nessuno: è il riferimento |
| **Codex** | Skill installer, oppure cartella `.agents/skills` | Le skill vanno chiamate una alla volta |
| **GitHub Copilot** (CLI, VS Code, agente cloud) | `.github/skills`, `.claude/skills` o `.agents/skills`; anche `gh skill`, ancora in anteprima | Strumenti e permessi dipendono dall'ambiente |
| **ChatGPT, Claude chat** | ZIP dalla release | Senza terminale: analisi e piani, non esecuzione completa |

**Regole per farle funzionare ovunque:**

- ogni skill contiene tutto ciò che le serve;
- nessuna istruzione dipende solo da Claude Code. Dove cambia, c'è un'alternativa;
- gli script usano solo la libreria standard di Python, e senza Python c'è la procedura a mano;
- se manca terminale, browser o GitHub, la skill lo dice e non finge;
- `audit`, dove non può richiamare le altre skill, elenca i comandi in ordine.

Oggi Copilot non è citato nei README e non è mai stato provato. Una prova reale su Codex e Copilot è prevista in fase 6.

## 11. Generale e specifico

- **Regole generali**, valide per ogni progetto.
- **Profili** per tipo (web, mobile, gioco, libreria, CLI), letti solo quando servono. Si parte dal web, gli altri nascono con il primo progetto reale di quel tipo.
- **Ricerca online** per il resto, alla versione installata.

Fonti in ordine: documentazione ufficiale e standard, avvisi di sicurezza, studi e libri riconosciuti, progetti maturi, infine blog.

## 12. Contraddizioni risolte

| # | Contraddizione | Decisione |
|---|---|---|
| C1 | Una issue per PR (v2) contro epiche (ora) | Epiche. `work_unit: issue` conserva il vecchio comportamento |
| C2 | `squash` contro commit separati | Commit separati nella PR, uno solo su `main` |
| C3 | Mai toccare la produzione contro controllo del sito | Sola lettura, tuo dominio, ok ogni volta: **confermato da te** |
| C4 | `repo-audit` deve sistemare contro audit in sola lettura | Trova `repo-audit`, realizza `solver` |
| C5 | Nessun rilascio automatico (v2) contro rilascio da `main` | Rilascio automatico: **confermato da te**. Si attiva per repo in `setup` |
| C6 | Sempre l'ultima versione contro codice non revisionato | Avvisi e documentazione aggiornati, skill e strumenti fissati |
| C7 | "È sicura" contro nessuna garanzia possibile | Verdetto legato a una versione, con le parti non controllate |
| C8 | Installare nulla senza ok contro strumenti sempre attivi | Un solo ok per l'elenco, poi esecuzione temporanea |

## 13. Modifiche tecniche

| Dove | Cosa |
|---|---|
| `skills/audit/`, `skills/legal-audit/` | Nuove skill |
| `scripts/capabilities.json` (nuovo) | Mappa delle esigenze: strumenti, librerie, skill |
| `scripts/inventory.py` | Rileva cosa è coperto e rifiuta un report con caselle vuote |
| `.github/workflows/` | Controllo settimanale degli strumenti archiviati o fermi |
| `skills/setup/references/tooling.md` | Dotazione per linguaggio e prova delle barriere |
| `skills/code-audit/references/checklist.md` | Cinque aree nuove e metodo di lettura |
| `skills/security-audit/` | Tabella degli ingressi, vita dei token, verdetto, reel |
| `skills/repo-audit/` | Docker, rilasci, documentazione |
| `skills/solver/` | Epiche, test una volta per epica, versione, rilascio |
| `scripts/findings.py` | Calcolo del verdetto |
| `scripts/devskills.py` | Nuove chiavi, stato delle epiche |
| `scripts/registry.json` | Nuove skill e nuovi strumenti |
| `shared/` | Regole su epiche, rilasci, sito pubblicato |
| `evals/`, `tools/benchmark.py`, `tests/` | Repository di prova e misure |
| README, CHANGELOG, manifest | Aggiornati, con Copilot e guida al passaggio |

**Configurazione:**

| Chiave | Valori | Predefinito |
|---|---|---|
| `work_unit` (nuova) | `epic`, `issue` | `epic` |
| `epic_max_issues` (nuova) | 2-10 | `8` |
| `published_url` (nuova) | indirizzo del sito o `null` | `null` |
| `releases` (esistente) | si aggiunge `on-main` | `off`, proposto in `setup` |
| `optional_skills` (esistente) | si aggiungono quelle del pacchetto | disattivate |

Le configurazioni attuali restano valide. Cambia il comportamento di `solver`, quindi la versione è la **4.0.0**.

## 14. Piano di lavoro

> Questo è il piano originale. Tutto è stato fatto su un solo branch invece che in sei PR. Cosa è stato raggiunto davvero, fase per fase, è in [dev-skills-v4.md](dev-skills-v4.md#plan-goals).

Ogni fase è una PR. Si passa alla successiva solo se la precedente funziona.

### Fase 1: mappa delle esigenze e sicurezza

- Mappa delle esigenze con il controllo delle caselle vuote, perché serve sia alla sicurezza sia al codice.
- Repository di prova con errori noti, poi le istruzioni.
- Scanner senza installazione, tabella degli ingressi, vita dei token, verdetto, reel.
- Prova su una copia di un progetto reale, senza mostrare il report esistente.

**Finita quando:** il test della dimenticanza riesce per ogni esigenza di base. L'audit ritrova i due problemi noti più importanti e almeno 6 degli 8 problemi medi. Trova tutti gli errori gravi inseriti apposta, non dà "pronto" con controlli mancanti e non modifica file. Si misurano falsi allarmi e token.

### Fase 2: codice

- Dotazione per linguaggio, cinque aree nuove, metodo di lettura, regole di scrittura per `solver`.
- Skill di terzi collegate.
- Prova su un repo **volutamente scritto male**, in TypeScript e Python: nomi incoerenti, duplicati, regex fragili, `any`, codice morto, dati non validati, test inutili.

**Finita quando:** trova almeno l'80% dei problemi inseriti e tutti quelli gravi, ogni barriera blocca un errore finto, segnala tutti gli strumenti e le librerie tolti apposta, e su Board Games Tracker non propone modifiche inutili.

### Fase 3: epiche

**Finita quando:** su un repository usa e getta produce epiche senza conflitti, una PR chiude tutte le sue issue, un secondo audit si aggiunge senza doppioni e un'interruzione riprende dal punto giusto.

### Fase 4: repository e rilasci

- Modello di rilascio, con i due difetti corretti.

**Finita quando:** nel repository di prova un merge genera tag, release e immagine. Due PR con la stessa versione danno un errore visibile. npm si prova senza pubblicare davvero.

### Fase 5: legale

- Tre casi: app personale, sito con analytics, SaaS europeo con AI.

**Finita quando:** non impone obblighi inutili all'app personale e trova i tracker prima del consenso.

### Fase 6: `audit` e compatibilità

**Finita quando:** un solo comando porta da un repo esistente a epiche pronte, e i percorsi principali sono provati anche su Codex e Copilot.

Le soglie sono obiettivi scelti da me. Dopo la prima misura si possono alzare.

## 15. Rischi

| Rischio | Contromisura |
|---|---|
| Un audit sembra completo ma perde errori, com'è già successo | Misura su errori noti, mappa delle parti non lette |
| Troppi strumenti, lentezza e avvisi inutili | Un solo strumento per esigenza, livelli B, C e A, controlli lenti fuori dal commit |
| Troppi token | Strumenti prima, un audit alla volta, report riusati, limite dichiarato |
| Il limite `deep` di 40.000 token potrebbe non bastare | Si misura in fase 1 |
| Istruzioni troppo lunghe, seguite peggio | Dettagli in file separati, letti solo quando servono |
| Epiche troppo grandi | Massimo 8 issue, divisione obbligatoria |
| Rilascio automatico di un errore | CI obbligatoria, immagine provata prima di `latest`, ritorno alla versione precedente |
| Strumento o skill compromessa | Versioni e digest fissati, sola lettura |
| Falsa sicurezza | Verdetto legato alla versione, mai "sicura" senza contesto |

## 16. Fonti principali

Verificate il 29-30 dicembre 2026.

- **Skill:** [Anthropic, best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Claude Code](https://code.claude.com/docs/en/skills), [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills), [VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- **Codice:** [Prettier e linter](https://prettier.io/docs/integrating-with-linters), [typescript-eslint, configurazioni](https://typescript-eslint.io/users/configs), [Ruff e Black](https://docs.astral.sh/ruff/formatter/black/), [lint-staged](https://github.com/lint-staged/lint-staged), [Knip](https://github.com/webpro-nl/knip), [Vulture](https://github.com/jendrikseipp/vulture), [deptry](https://github.com/osprey-oss/deptry), [checklist Python](https://pydevtools.com/tooling-checklist/), [catalogo di strumenti](https://github.com/analysis-tools-dev/static-analysis)
- **Sicurezza:** [OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0), [limiti degli strumenti statici su codice generato da AI](https://arxiv.org/html/2602.05868v1), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- **Strumenti:** [Gitleaks](https://github.com/gitleaks/gitleaks), [Semgrep](https://github.com/semgrep/semgrep), [avviso su Trivy](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- **Rischio delle skill esterne:** [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/), [Orca Security](https://orca.security/resources/blog/ai-agent-skill-supply-chain-security/)
- **Rilasci:** [npm, trusted publishing](https://docs.npmjs.com/trusted-publishers), [GitHub, immagini Docker](https://docs.github.com/actions/guides/publishing-docker-images)
- **Legale:** [Commissione UE, Cyber Resilience Act](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en)

**Da verificare durante le fasi**, citati per conoscenza generale: OWASP MASVS, gli strumenti per i linguaggi diversi da JavaScript e Python e le librerie della sezione 4.5. Degli strumenti della sezione 4.4 ho controllato quasi sempre che il repository sia attivo, non la qualità dei risultati.
