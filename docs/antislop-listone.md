# Listone antislop per app e webapp

Raccolto il 1° gennaio 2027 dai reel di quattro account: Charles (**C**), Luigi (**L**), Niki (**N**), Zander (**Z**). La lettera dopo ogni voce dice chi la sostiene. I doppioni sono uniti. La [sezione 7](#7-aggiunte-dal-web) e la [sezione 8](#8-seconda-passata-il-livello-che-manca-agli-altri) aggiungono voci trovate online. La [sezione 9](#9-design-tips-cosa-fare-per-farlo-bello) raccoglie i design tips. Per lavorare su un progetto vero, parti dal [percorso completo](#il-percorso-completo).

**Come usarlo.** Un segnale da solo non è un difetto: una pagina sembra fatta dall'AI quando se ne accumulano tanti senza un motivo. Per ogni elemento la domanda è: «se lo tolgo, l'utente perde qualcosa?». Se no, si toglie.

Se hai fretta, vai alla [versione corta da incollare](#versione-corta-da-incollare).

## 1. Segnali visivi

### I più citati

| Segnale | Cosa fare invece | Fonti |
|---|---|---|
| Gradiente viola, o da viola a blu | Colore del prodotto o del marchio, una tinta scelta da te | C L N |
| Tre card in fila con icona, titolo e due righe | Una funzione grande mostrata davvero, le altre in secondo piano | C N |
| Icone sparkle e badge «AI» | Toglierli. Se serve un'icona, che dica cosa fa | C N |
| Tutto dentro una card, card dentro card, bordi ovunque | Raggruppare con lo spazio. Superficie o bordo solo per dare enfasi | C Z |
| Pillola o badge sopra il titolo | Toglierlo se non dà un'informazione nuova | C N |
| Eyebrow (la riga piccola sopra il titolo) che ripete il titolo | Toglierla | C |
| Vetro smerigliato su tutto | Solo dove c'è contenuto che scorre sotto, e sui controlli principali | C L N |
| Bagliori e sfere sfocate dietro la hero | Immagine vera del prodotto, o un gradiente curato con un po' di grana | C N |
| Bento grid infinite o con riquadri vuoti | Una griglia solo se ogni riquadro ha un contenuto diverso | C N |
| Tutto che appare in dissolvenza allo scroll | Animare poche cose, in ordine di importanza | C N |
| Recensioni finte, numeri inventati, loghi di aziende finte | Prove vere. Se non ci sono, niente sezione | C L N |
| Emoji come icone o in ogni titolo | Un solo set di icone | C N |
| Spaziature a caso (8 px sopra, 40 sotto) | Una scala di spazi, uguale sui lati corrispondenti | N Z |
| Troppi colori che chiedono attenzione | Neutri più un solo accento, sull'azione principale | C L N Z |

### Colore e sfondo

1. Sfondo crema, soprattutto con serif e terracotta. **C**
2. Testo del titolo in gradiente. **N**
3. Gradiente scuro dietro la hero, sfondi «Monet», loghi iridescenti. **C**
4. Troppe sfumature e opacità dello stesso colore. **C**
5. Dithering, ASCII sulle immagini o sui video, texture procedurali. **C**
6. Dark mode a basso contrasto. **N**
7. Superfici chiare lasciate dentro la dark mode. **Z**
8. Fasci di luce che seguono il cursore. **N**

### Layout e decorazioni

9. Pallini verdi che pulsano. **C**
10. Freccia su ogni bottone. **C**
11. Puntini tra le parole. **C** (Zander li usa per compattare i metadati: lì hanno una funzione)
12. Sezioni numerate 01, 02, 03 senza una sequenza vera. **C**
13. Bordo colorato sul lato sinistro delle card. **C**
14. Linee sottili ovunque, troppi divisori. **C Z**
15. Finte finestre di terminale, breadcrumb in stile codice. **C N**
16. Finte dashboard nella hero, nessuna demo del prodotto vero. **C N**
17. Diagrammi decorativi con linee luminose, diagrammi troppo dettagliati. **C**
18. Marquee senza fine. **C**
19. Tela infinita senza motivo. **C**
20. Squircle messi perché vanno di moda. **C**
21. Tre piani di prezzo fotocopia. **N**
22. shadcn/ui lasciato com'è, icone Lucide ovunque. **N**
23. Banner «Welcome back» che occupa la parte migliore dello schermo. **N**
24. Dati ripetuti due volte nella stessa pagina. **N**
25. Loader pixelati. **C**

### Immagini

26. Foto stock, foto AI sognanti, prodotti che sembrano di plastica. **C N**
27. Stili diversi mischiati nella stessa pagina. **N**
28. Blob 3D a caso. **N**
29. Sfondi confusi, nessuno spazio per il testo. **N**
30. Logo diverso da un mockup all'altro. **N**
31. Ritagli sbagliati su mobile. **N**
32. Immagine hero che non dice niente del prodotto. **N**

### Tipografia

33. Una parola in corsivo nel titolo. **C**
34. Instrument Serif. **C**
35. Mono dove non c'è codice né dati. **C**
36. Sottotitoli TUTTI MAIUSCOLI, bottoni maiuscoli. **C Z**
37. Spaziatura tra lettere troppo stretta. **C**
38. Punto alla fine dei titoli. **C**
39. Font usati quasi sempre dall'AI: Inter, Roboto, Arial, Instrument Serif, Instrument Sans, Fraunces, Playfair Display, Geist, Space Grotesk, Bricolage Grotesque, JetBrains Mono, Space Mono. **C N**

Alternative citate: Switzer, Satoshi, Cabinet Grotesk, EB Garamond, Red Hat, IBM Plex Mono, Commit Mono, Departure Mono; ABC Diatype, TWK Lausanne, Söhne Mono, GT Alpina, Tiempos, Aeonik, PP Mori. Cataloghi: Fontshare, Collletttivo, Uncut. Controlla sempre la licenza di ogni font. **C N Z**

## 2. Segnali nel testo

1. Lineette lunghe ovunque. **C N**
2. «Non è X, è Y», «Più di X, è Y». **C N**
3. Frasi di due parole in fila. **C**
4. «No clutter. No noise.» e simili. **C**
5. Parole di moda vuote: «Digital magic», «Bring your vision to life». Scrivi cosa fai. **N**
6. «quiet» e «real» usate come complimento. **C**
7. Bottoni vaghi: «Get started» con che cosa? **L N**
8. Testo che ripete titolo, etichetta o icona. **C**
9. Promesse senza prova. «Siamo i numeri uno» non convince: di' per chi sei adatto. **L N**
10. Recensioni senza cognome. **C**
11. Parole spia in inglese: *this matters, dependable, quietly, genuinely, steady, practical, why X matters, thoughtful, meaningful, well beyond, clearer, builds trust, modest, reflects, broader, polished, crowded, manageable, signals, at its core, often called, no single, the result is, looking ahead, together these, what comes next?, in plain terms, a real difference, the good news is, just as important, rather than simply, especially valuable, adds another layer.* **C**

## 3. Regole per costruire bene

### Gerarchia

1. Una sola azione primaria per schermata. Le altre secondarie o testuali. **C L N Z**
2. Un numero protagonista, gli altri sotto e più piccoli. **L Z**
3. Togli contenuto prima di aggiungerne. **C Z**
4. Poche linee di allineamento. **C Z**
5. Prova sfocatura: se non sai dove guardare, la gerarchia non funziona. Ripetila in scala di grigi. **C L N**
6. Metti in alto la cosa più importante, non quella più decorativa. **N Z**
7. Progressive disclosure: il resto dietro «Altro». **Z**
8. Ingrandire non è sempre la soluzione: spesso basta rimpicciolire ciò che sta intorno. **Z**

### Spazio e allineamento

9. Scala di spazi a multipli di 4, con gap tra gruppi almeno doppio di quello interno. **C L Z**
10. Testo lungo e card prodotto a sinistra, non centrati. **C L Z**
11. Raggio interno + padding = raggio esterno (24 + 16 = 40). **C L Z**
12. Icona alta quanto l'interlinea del testo (20 px), 8 px tra i due. **Z**
13. Ritocco ottico: l'icona play va un po' a destra, le forme tonde un po' più grandi. **C N**
14. Più padding ai lati che sopra nei bottoni, con larghezza minima. **C Z**
15. Più spazio sopra un titolo che sotto. **C**

### Colore

16. 60-30-10: sfondo, contenuti, accento. **C L N**
17. Due colori calmi e uno forte, solo dove deve andare l'occhio. **L N**
18. Il colore del marchio può non passare il contrasto: crea una versione più scura per i bottoni. **Z**
19. Grigi e ombre leggermente tinti, non neri puri. **C**
20. Dark mode: lo sfondo è il più scuro, le superfici salgono di luminosità. Colori meno saturi. **C Z**
21. Scrim con gradiente da 0% per il testo sulle foto, non una fascia piena. **C Z**
22. Mai comunicare solo col colore. Se il marchio è rosso, l'azione distruttiva deve distinguersi anche per stile e parole. **C Z**
23. Nomi di colore per funzione (`surface`, `text`, `border`), non per valore. **C Z**

### Tipografia

24. Poche dimensioni, poche grassettature. Corpo regolare. **C L Z**
25. Titoli con interlinea circa 1,1, corpo circa 1,5-1,6. **C Z**
26. Lettere più strette solo nei titoli grandi. **Z**
27. Testo minimo 12 px. **Z**
28. Numeri tabellari e allineati a destra nelle tabelle. **C**
29. `text-wrap: balance` sui titoli, massimo due righe. **C**
30. Sentence case. **C Z**

### Bottoni, menu e card

31. Verbo + cosa: «Elimina file», «Crea account», «Ordina con 7 € di sconto». **C L Z**
32. Tutti gli stati: normale, hover, focus, premuto, disabilitato, in caricamento. **C Z**
33. Card tutta cliccabile, senza un bottone su ognuna. Un solo link vero, con nome accessibile. **Z**
34. Bottoni con sola icona: tooltip e nome accessibile, scorciatoia se c'è. **Z**
35. Barra in basso per navigare, non per azioni. Icona più etichetta, stato attivo chiaro. **Z** (Zander si contraddice: in due reel ci mette «crea»)
36. Menu mobile: lista semplice a gruppi, un solo comando per aprire e chiudere. **Z**
37. Menu laterale corto: nel reel di Luigi da 14 voci a 6. **L Z**
38. Carosello: miniature o controlli visibili, non pallini minuscoli. Se avanza da solo, tasto pausa. **Z**
39. Niente scroll orizzontale della pagina. **C**

### Form

40. Etichetta sempre visibile. Il placeholder non la sostituisce. **C L Z**
41. Chiedi solo ciò che serve, a gruppi o una domanda alla volta. **C L N Z**
42. Da 2 a 7 opzioni: radio o chip, non un menu a tendina. **Z**
43. Spazi: 8 px etichetta-campo, 4 px campo-aiuto, 20 px tra campi, 24 px prima del bottone. **Z**
44. Requisiti della password mostrati prima, non dopo l'errore. Tasto mostra/nascondi. **L Z**
45. Errore accanto al campo. Validazione all'uscita, poi in tempo reale dopo il primo errore. **C L**
46. Non cancellare mai ciò che l'utente ha scritto. **L**
47. Invio da tastiera funzionante, autofill, tipo di tastiera giusto. **C L N**
48. Blocca il doppio invio e cambia l'etichetta durante l'attesa. **C**
49. Accesso e registrazione insieme, con accesso social. **Z**

### Stati e messaggi

50. Errore: cosa è successo e cosa fare adesso, senza codici per sviluppatori. **L**
51. Nessun risultato: ripeti la ricerca, proponi la correzione e i risultati vicini. **L**
52. Conferma: «Eliminare il file?» con cosa si perde, non «Sei sicuro?». Prima Annulla, poi l'azione. **L Z**
53. Stato vuoto con una prossima azione. **C**
54. Date leggibili: «venerdì 27», non «3-5 giorni lavorativi». **L Z**
55. Undo che rimette l'elemento dov'era. **N**

### Dashboard e dati

56. Ogni numero deve rispondere a «è tanto o poco?»: confronto, tendenza o obiettivo. **N Z**
57. Prima le risposte (siamo in ritardo? fuori budget?), poi le tabelle. **L**
58. Colore forte solo per ciò che non va. **L**
59. Linee dritte con griglia e periodo, non curve ondulate. **Z**
60. Etichetta a sinistra, valore a destra nelle liste. **Z**
61. Dati realistici nei mockup, non lo stesso nome ripetuto. **Z**

### Landing e onboarding

62. In pochi secondi: cosa fai, per chi, qual è il prossimo passo. **L N Z**
63. Mostra il prodotto in uso già nella prima schermata. **C N**
64. Prezzo completo presto, acquisto come ospite. **L**
65. Newsletter: il beneficio, non «Iscriviti». **Z**
66. Ogni sezione ha un compito diverso dalla precedente. **N**

### Movimento

67. Entrate con ease-out, spostamenti con ease-in-out, sotto i 300 ms. **C**
68. Bottone premuto a 0,97. Entrata da 0,95-0,97, mai da zero. **C N**
69. Popover e menu nascono da chi li apre. **C N Z**
70. La direzione racconta: avanti da destra, indietro da sinistra. **C N Z**
71. Animazioni interrompibili. **C N**
72. Niente animazione su azioni da tastiera o ripetute di continuo. **C**
73. Ordine: prima il titolo, poi il resto, con ritardi piccoli. **C Z**
74. Anima `transform` e `opacity`. Rispetta `prefers-reduced-motion`. **C** (la seconda parte è nostra, in `ux-audit`)
75. Niente rimbalzi sull'interfaccia di tutti i giorni. **C**

### Mobile

76. Progetta prima lo schermo piccolo. **Z**
77. Input da almeno 16 px, altrimenti iPhone fa zoom. **C**
78. Area di tocco: 44 px consigliati. Il minimo WCAG 2.2 AA è [24 × 24](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). **C Z**
79. `100svh` o `100dvh`, non `100vh`. **C**
80. Hover solo dentro `@media (hover: hover)`. **C**

### Velocità percepita

81. Skeleton con la forma del contenuto, non spinner. **C L**
82. Aggiornamento ottimistico, con ritorno indietro se fallisce. **C L**
83. Dati in cache subito, poi aggiornati. **L**
84. Spazio riservato alle immagini e font di riserva della stessa misura: niente salti. **C L**
85. Ricerca con attesa breve e richieste vecchie annullate. **L**
86. Liste lunghe virtualizzate, immagini nel formato e nella misura giusti. **L**
87. Precarica la pagina successiva quando l'utente ci passa sopra. **L**

### Fiducia, prima di pubblicare

88. Privacy, termini, dati dell'azienda e contatti veri. **C L N**
89. Niente chiavi API nel frontend, database protetto, limite di spesa. **C L N**
90. Testo alternativo, contrasto, uso da tastiera. **L N**
91. Anteprima social e meta tag. **C L**
92. Stati di errore e di assenza dati provati davvero. **N Z**

## 4. Come chiederlo all'AI

1. Dai uno o due riferimenti che ti piacciono e spiega perché. **C L**
2. Scegli tu font, colori e raggio. Se li lasci all'AI ottieni i valori medi. **C**
3. Scrivi i divieti in un file del progetto (`DESIGN.md`), non in ogni prompt. **C**
4. Parti dal wireframe, chiedi più varianti, scegline una. **C**
5. Chiama le cose col loro nome: «serif condensato», non «un font bello». **C N**
6. Evita «world-class designer» e le liste di sezioni obbligatorie: è da lì che nascono le recensioni inventate. **L**
7. Usa il design system già presente prima di inventare componenti. **C Z**

## 5. Dove gli account si contraddicono

| Tema | Le posizioni | Scelta proposta |
|---|---|---|
| Glass, gradienti, squircle, dithering | Presentati sia come slop sia come tecnica da imparare | Ammessi solo se hanno un motivo e in un punto |
| Lucide e shadcn | Niki: segnale di AI. Zander: ottima libreria | Vanno bene, ma adattati al progetto |
| Etichette nei campi | Zander elogia quelle flottanti di Revolut, Luigi le vuole sopra | Sopra. Flottanti solo se restano leggibili |
| Icone nei menu | Zander le toglie da un menu e le elogia in Uber | Su tutte le voci o su nessuna |
| Card senza bottone | Zander le vuole così, Luigi mette il prezzo accanto al bottone | Dipende: catalogo senza, acquisto rapido con |
| Uscita delle animazioni | Charles: ease-out. Il nostro `ux-audit`: ease-in | Da decidere se integriamo la lista |
| Sentence case o Title Case | Charles il primo, Zander spesso il secondo | Sentence case |

## 6. Da non copiare alla cieca

- **Azione al tocco invece che al rilascio** (Luigi, per guadagnare 100 ms): di norma [viola WCAG 2.5.2, livello A](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html), perché non si può più annullare. Meglio dare subito il riscontro visivo ed eseguire al rilascio.
- **Urgenza finta, scarsità, paura di perdere**: presentate come psicologia utile, sono trucchi contro l'utente.
- **Percentuali di conversione** (per esempio «+55% di clic arrotondando i bottoni») e cifre su multe: non verificate.
- **Accento con sezione aurea o Fibonacci**: un punto di partenza, non una regola. Controlla il contrasto.
- **Opacità 70/60 in dark mode**: può abbassare troppo il contrasto. Meglio colori dedicati.
- **Interlinea 100% e −5% tra le lettere** (Zander): solo per titoli grandi.
- **Bottoni magnetici e luce che segue il mouse** (Niki): la seconda è nella sua stessa lista di segnali AI.
- **Supporto dei browser**: `interpolate-size` [solo su Chromium](https://caniuse.com/mdn-css_properties_interpolate-size_allow-keywords), `text-wrap: pretty` [non risulta su Firefox](https://caniuse.com/mdn-css_properties_text-wrap_pretty). Usali come miglioria, non come base.

## 7. Aggiunte dal web

Voci che nei reel non c'erano. Fonti: **I** [catalogo Impeccable](https://impeccable.style/slop), **V** [linee guida Vercel](https://github.com/vercel-labs/web-interface-guidelines), **K** [Krebs, 1.590 pagine Show HN](https://adriankrebs.ch/blog/design-slop/), **7** [77Labs, che riprende anche la Design Review di Y Combinator](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded), **G** [Nielsen Norman Group](https://nngroup.com/articles/ai-prototyping/).

### Altri segnali visivi

1. Griglia di linee sottili come sfondo decorativo. **I**
2. Icona in un quadratino arrotondato sopra il titolo di ogni card. **I K**
3. Bordo sottile insieme a un'ombra molto larga su ogni card. **I**
4. Ombra dura spostata e bordi spessi, se lo stile non è neobrutalista apposta. **I**
5. Strisce ripetute come decorazione. **I**
6. Cursore lampeggiante finto nella hero. **I**
7. Illustrazioni fatte di forme base, mascotte disegnate in SVG alla buona, ritagli a strappo in CSS. **I**
8. Immagine coperta da una velatura quasi piena: c'è ma non si vede. **I**
9. Fila di grandi numeri (`10M+`, `99.9%`) come sezione fissa. **I K**
10. Card piccole con raggio enorme. **I**
11. La stessa distanza ovunque: nessun ritmo tra elementi vicini e sezioni. **I**
12. Dimensioni del testo troppo simili tra titolo e corpo. **I**
13. Titolo lunghissimo a dimensione gigante. **I**
14. Dark mode fissa con testo grigio medio. **K**
15. Scroll bloccato per far vedere un'animazione. **7**
16. Informazioni visibili solo al passaggio del mouse. **7**

Nello studio di Krebs il 22% delle pagine aveva almeno 4 di 16 segnali, il 46% nessuno o uno. Il conteggio è automatico, con un 5-10% stimato di falsi positivi: sono abitudini comuni, non una prova.

### Altri segnali nel testo

17. «Unleash», «Elevate», «Supercharge», «Seamless», «Empower», «World-class». **I 7**
18. Chiudere ogni sezione con una frasetta a effetto: «Non una funzione. Una piattaforma.» **I**
19. Liquidare qualcosa chiamandolo «theater». **I**
20. La stessa etichetta ripetuta tre volte nella stessa card. **I**

### Segnali di prodotto non finito

21. Favicon del framework, titolo «Vite + React» o «Create Next App». **7**
22. Badge «Built with…» e dominio gratuito del builder. **7**
23. Link del footer che non portano da nessuna parte. **7**
24. Home curata e pagine interne vuote o rotte. **7**
25. 404 quando si ricarica una pagina interna. **7**
26. Spinner a tempo senza una vera richiesta, dati che spariscono al refresh. **7**
27. Errori JavaScript al caricamento, contenuti rimasti invisibili perché l'animazione non è partita. **I 7**
28. `alert()` del browser al posto di un messaggio progettato. **7**
29. Prezzo o accesso a pagamento controllati solo nel browser. **7**

### Altre regole per costruire

**Navigazione e stato**

30. Filtri, schede e pagina stanno nell'URL, così si possono condividere. **V**
31. Indietro e Avanti ripristinano lo scroll. **V**
32. I link sono veri link: funzionano il clic centrale e «apri in nuova scheda». **V**
33. Nessun vicolo cieco: ogni schermata offre un passo successivo. **V**

**Form**

34. Non bloccare mai l'incolla, compatibilità con password manager e codici 2FA. **V**
35. All'invio, il focus va sul primo errore. **V**
36. Avviso prima di perdere modifiche non salvate. **V**
37. Il bottone resta attivo fino all'invio, così gli errori si vedono. **V**
38. Checkbox e testo sono un'unica area cliccabile. **V**

**Layout e testo**

39. Righe di testo sotto gli 80 caratteri circa. **I**
40. Niente testo grigio su sfondo colorato: usa una tinta più scura dello sfondo. **I**
41. L'hover non deve spostare gli elementi vicini. **I**
42. Menu e tooltip non tagliati dal contenitore. **I**
43. Regge testi cortissimi e lunghissimi, zero elementi e mille elementi. **V**
44. Date, numeri e valute nel formato della lingua dell'utente. **V**
45. Spazio per tacca e barra di sistema (`env(safe-area-inset-*)`). **V**
46. Mai disattivare lo zoom del browser. **V**
47. Provare anche su schermi larghissimi. **V**

**Movimento e temi**

48. Mai `transition: all`. **V**
49. Ciò che si muove da solo per più di 5 secondi ha un tasto pausa. **V**
50. Il contenuto deve essere leggibile anche se l'animazione non parte. **I 7**
51. Ogni trascinamento ha un'alternativa con clic e tastiera. **V**
52. `color-scheme: dark` nel tema scuro, così barre e controlli nativi si adattano. **V**

**Metodo**

53. Dai all'AI esempi visivi, non solo descrizioni: con richieste generiche lo stile esce generico. **G**
54. Controlla sempre raggruppamento e spazi: sono i dettagli che l'AI sbaglia anche con richieste precise. **G**

## 8. Seconda passata: il livello che manca agli altri

Altre fonti: **O** [guida frontend di OpenAI](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4), **A** [skill frontend-design di Anthropic](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), **D** [catalogo avoid-ai-design](https://github.com/funboy322/avoid-ai-design/blob/main/references/ai-tells-catalog.md), **U** [62 regole di Unmistakable](https://github.com/AntonioCardenas/unmistakable/blob/main/references/commands-and-audit-rubric.md), **P** [Open Design](https://github.com/nexu-io/open-design/blob/main/craft/anti-ai-slop.md), **R** [Rauno Freiberg](https://github.com/raunofreiberg/interfaces), **J** [Jakub Krehel](https://github.com/jakubkrehel/make-interfaces-feel-better), **M** [MotherDuck sulle dashboard](https://motherduck.com/blog/vibecoding-dashboards-best-practices/), **B** [NN/g sui chatbot](https://nngroup.com/articles/ai-chatbots-design-guidelines), **T** [checklist VP0 per app](https://vp0.com/blogs/ai-built-app-design-checklist) (vende una libreria di design).

### Lo slop di secondo livello

Chi evita il viola finisce quasi sempre in uno di questi posti. Non sono sbagliati: lo diventano quando andrebbero bene per qualsiasi altro prodotto.

1. Crema, serif elegante e accento terracotta. **A D**
2. Quasi nero con un solo accento verde acido o rosso vermiglio. **A D**
3. Finto giornale: filetti, zero raggio, colonne fitte, per un prodotto che non è editoriale. **A D**
4. Verde smeraldo o petrolio al posto del viola. **D**
5. Blu notte o ardesia «perché è serio», marrone espresso con arancione. **D**
6. Palette di una tinta sola: sfondo, testo e accento tutti blu. **D**
7. Primo schermo allagato da un colore piatto e vivace. **D**
8. Grana, disegni a mano e collage usati solo per sembrare umani. **D**

### Cinque prove da fare su ogni schermata

9. **Concorrente:** se togli il menu, potrebbe essere la pagina di un altro marchio? **O**
10. **Sagoma:** riduci lo screenshot a blocchi neri. È la sequenza hero, loghi, funzioni, prezzi, FAQ? **D P**
11. **Card:** se togli bordo, ombra e sfondo, si capisce ancora? Allora non serve la card. **O**
12. **Taglio:** se la pagina migliora senza il 30% del testo, continua a tagliare. **O**
13. **Scelta:** saresti arrivato alla stessa soluzione per un prodotto diverso? Se sì, è un default. **A D**

### Altri segnali visivi

14. Mockup del prodotto inclinato in 3D: mostralo dritto e leggibile. **D**
15. Numeri che salgono da zero allo scroll, titolo che si scrive da solo. **D**
16. Ogni card si solleva in hover, anche se non è cliccabile. **D**
17. Stesso raggio e stessa ombra su tutto, senza gerarchia. **A D**
18. Spunte dentro cerchi colorati su ogni riga. **D**
19. Chip di stato ovunque senza uno stato vero. **D**
20. Cinque stelle su ogni recensione. **D**
21. Footer standard a quattro colonne con newsletter finta. **D**
22. Effetti di libreria lasciati uguali alla demo (Aceternity, Magic UI). **D**
23. Illustrazioni di pacchetti pronti (unDraw, Storyset), omini con testa piccola e braccia lunghe. **D U**
24. Icone di famiglie, spessori e misure diverse. **U**
25. Scritta «Scroll» con freccia in fondo alla hero. **U**
26. Badge e adesivi appoggiati sopra l'immagine principale. **O**
27. Font dichiarato nel CSS ma mai caricato: l'utente vede quello di riserva. **D**
28. Pagine dello stesso prodotto con font, colori o raggi diversi. **D**

### Testi

29. Il nome dell'azione resta uguale: «Pubblica» porta a «Pubblicato». **A D**
30. Parla come l'utente: «notifiche», non «configurazione webhook». **A**
31. Niente scuse e niente «Qualcosa è andato storto». **A D**
32. Terne: «Più veloce, più semplice, più intelligente». **D**
33. Nomi di esempio sempre uguali, «Acme Inc», «John Doe». **D**
34. Il testo dell'interfaccia non commenta il design e non ripete il prompt. **O**
35. Nelle app niente slogan: il titolo dice cosa c'è in quell'area. **O**
36. Da [Wikipedia, segni di scrittura AI](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing): «funge da» al posto di «è», importanza gonfiata («un momento cruciale»), fonti vaghe («gli esperti dicono»), conclusioni con «sfide e prospettive», grassetti ovunque.

### App, dashboard e grafici

37. Fila di quattro KPI con «+20,1% dal mese scorso» e ciambella accanto. **D**
38. Dashboard piena di moduli pronti: consigli AI, suggerimento del giorno, novità, azioni rapide. **D**
39. Onboarding di tre slide con pallini: meglio iniziare dal primo compito vero. **D**
40. Parti dalla domanda a cui la schermata risponde, poi scegli il grafico. **M**
41. Andamento: linea. Classifica: barre. Relazione: dispersione. **M**
42. Barre sempre da zero, niente 3D, niente doppi assi scollegati, niente torte con tante fette. **M**
43. Etichette sul grafico invece della legenda, quando ci stanno. Fonte e periodo sempre visibili. **M**
44. Colori con un significato, non arcobaleno. **M**

### App native

45. Navigazione della piattaforma: su iPhone barra in basso e gesto indietro, non hamburger. **T**
46. Dimensione del testo di sistema (Dynamic Type) e VoiceOver provati davvero. **T**
47. Massimo cinque stili di testo per schermata. **T**
48. Chiedi esplicitamente le convenzioni attuali di iOS o Android, e controllale sulla documentazione: «fai un'app mobile» non basta. (da [un articolo](https://uxdesign.cc/do-ai-models-design-apps-that-look-native-321a88574a6a) letto solo in estratto)

### Funzioni AI e chatbot

49. Dì cosa sa fare, non «Chiedimi qualsiasi cosa». **B**
50. Domande suggerite come bottoni, legate alla pagina aperta. **B**
51. Un solo punto di accesso alla chat, disponibile in tutte le pagine. **B**
52. Non trascinare l'utente alla fine della risposta mentre legge. **B**
53. Risposte brevi con dettagli a richiesta, finestra ridimensionabile, contenuto salvabile. **B**

### Rifiniture

54. Il grassetto non cambia in hover o da selezionato: sposterebbe il testo. **R**
55. Cambiare tema non deve animare tutta la pagina. **R**
56. Copia riuscita: spunta sul bottone, non una notifica. **R**
57. Gli interruttori agiscono subito, senza conferma. **R**
58. Nessuno spazio morto tra le voci di una lista. **R**
59. Le decorazioni non intercettano i clic. **R**
60. Le animazioni in ciclo si fermano fuori dallo schermo. **R**
61. Annulla non si sposta mentre salvi, lo spinner non lampeggia per un istante. **J**
62. Un pannello chiuso non si raggiunge con Tab. **J**
63. Riguarda le animazioni al 10% della velocità per trovare gli scatti. **J**
64. Immagine principale mai in `loading="lazy"`. **U**

### Onestà e accessibilità: i difetti che non si vedono

65. **Trucchi non richiesti.** In [uno studio su 1.296 componenti e-commerce](https://arxiv.org/abs/2502.13499) generati dall'AI, il 55,8% conteneva almeno un design ingannevole. Chiedere «più vendite» li aumentava. Cerca timer finti, rifiuto nascosto, costi che compaiono tardi.
66. **Rifiutare è facile quanto accettare**, e disdire quanto iscriversi.
67. **Errori più comuni sul web**, secondo [WebAIM 2026](https://webaim.org/projects/million/): contrasto basso (83,9% delle home), immagini senza alternativa (53,1%), campi senza etichetta (51%), link vuoti (46,3%), bottoni vuoti (30,6%).
68. **Il link «salta al contenuto» deve funzionare**, non solo esserci: in [una prova su 15 siti fatti con l'AI](https://stacker.com/stories/ai/study-ai-coding-tools-do-not-write-accessible-code) 12 lo avevano e in nessuno spostava il focus. La prova è di AudioEye, che vende strumenti di accessibilità.

### Il percorso completo

1. **Soggetto.** Scrivi che prodotto è, chi lo usa e qual è il compito della schermata. I colori e le forme vengono dal suo mondo.
2. **Piano.** 4-6 colori con un ruolo, uno o due font, una griglia, un solo elemento memorabile.
3. **Controllo del piano.** Passa le prove 9 e 13 prima di scrivere codice. Se somiglia a un default, cambia quella parte.
4. **Costruzione.** Contenuti veri, tutti gli stati, componenti già esistenti.
5. **Automatico.** Contrasto, errori in console, overflow, link morti, un detector se c'è.
6. **A occhio.** Screenshot a 375, 768, 1440 px, in chiaro e scuro. Sfocatura, sagoma, scala di grigi.
7. **A mano.** Solo tastiera, zoom 200%, movimento ridotto, testi lunghissimi, zero dati, rete lenta.
8. **Togli.** Elimina almeno una decorazione. Poi fermati: se è già intenzionale, non inventare problemi.

**Cosa viene prima.** Ciò che l'utente o il marchio ha scelto vince su ogni voce di questa lista. Poi vengono accessibilità e funzionamento, poi la chiarezza, infine lo stile. Un controllo senza segnalazioni non basta: dice che mancano i cliché, non che il design è buono.

**Dove le fonti litigano.** OpenAI vuole la hero a tutto schermo con immagine e sconsiglia gli sfondi piatti; Unmistakable preferisce superfici piatte e vieta quasi ogni gradiente. OpenAI sconsiglia i numeri nella prima schermata; per una dashboard invece sono il contenuto. Decide il prodotto, non la regola.

## 9. Design tips: cosa fare per farlo bello

Le sezioni prima dicono soprattutto cosa evitare. Questa dice da dove partire. Fonti: **H** [Anthony Hobday, regole sicure](https://anthonyhobday.com/sideprojects/saferules/), **E** Erik Kennedy, [parte 1](https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html), [parte 2](https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html) e [abbinare i font](https://learnui.design/blog/guide-pairing-fonts.html), **W** [Adham Dannaway, 16 regole](https://threadreaderapp.com/thread/1635652394951254017.html), **X** [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale), **F** [Practical Typography](https://practicaltypography.com/summary-of-key-rules.html), **S** [riassunto di terzi di Refactoring UI](https://cdn.jsdelivr.net/npm/claude-code-skills@0.5.0/data/skills/ux-ui-design-system/references/refactoring-ui.md). Le voci con **nostra** sono sintesi mie.

### Se qualcosa non va, parti da qui

Tabella **nostra**, costruita sulle regole di questo file.

| Ti sembra | Prova nell'ordine |
|---|---|
| Piatto, noioso | Un salto più forte tra titolo e corpo, poi un'immagine vera del prodotto, poi un accento in un solo punto |
| Confuso | Togli elementi, raddoppia lo spazio tra i gruppi, lascia una sola azione piena |
| Economico | Allinea tutto a poche linee, riduci font e grassettature, uniforma icone e raggi |
| Pesante | Via bordi e divisori, spazio al loro posto, icone e testi secondari più chiari |
| Vuoto | Contenuto vero e più grande, colonna più stretta. Non aggiungere decorazioni |
| Generico | Una cosa che solo questo prodotto può mostrare: i suoi dati, il suo materiale, il suo lessico |
| Slegato | Una sola scala di spazi, un solo modo di dare profondità, neutri tutti caldi o tutti freddi |

### Metodo

1. Disegna prima in scala di grigi. Il colore arriva per ultimo e con uno scopo. **E**
2. Parti con troppo spazio e toglilo, non il contrario. **E S**
3. Ogni scelta deve avere una spiegazione: spazio, misura, colore, ombra. **H**
4. Raccogli esempi fatti bene e chiediti perché funzionano, prima di inventare. **E**

### Gerarchia

5. Tre livelli bastano: principale, secondario, di contorno. **S**
6. Non usare solo la dimensione: peso e colore del testo spesso bastano. **S**
7. Bilancia: se un elemento è grande, alleggeriscilo in peso o colore. Solo il titolo della pagina può avere tutto al massimo. **E**
8. In una fila metti l'elemento più pesante sul bordo esterno, poi gli altri in ordine. **H**
9. Sfondo complesso con contenuto semplice, o il contrario. Mai complesso su complesso. **H**
10. Ciò che non si clicca non deve somigliare a un bottone o a un link. **W**

### Spazio e griglia

11. Scala pronta: 4, 8, 12, 16, 24, 32, 48, 64, 96. **S**
12. Il margine interno di un riquadro è uguale o maggiore dello spazio tra i suoi elementi. **H**
13. Ogni elemento è allineato ad almeno un altro. **H**
14. Griglia a 12 colonne: si divide in 2, 3, 4 e 6. **H**
15. Misura lo spazio tra i punti di contrasto che l'occhio vede, non tra i contorni invisibili. **H**
16. Fitto per chi usa lo strumento ogni giorno, arioso per chi arriva la prima volta. **S**

### Tipografia

17. Scala pronta: 12, 14, 16, 20, 24, 32, 48. Massimo 2-3 misure per componente. **S**, adattata
18. Corpo da 16 px in su, righe di circa 70 caratteri (45-90 al massimo). **H F**
19. Più il testo è grande, meno spazio tra lettere e righe. Più è piccolo, più ne serve. **H**
20. Maiuscolo solo per testi brevissimi, con il 5-12% di spazio in più tra le lettere. **F**
21. Due font al massimo. Per un'app spesso ne basta uno. **H W**
22. Scrivi tre aggettivi del marchio, poi cerca un font che li suggerisca senza recitarli. **E**
23. Scegli prima il font del corpo: minuscole alte e forme aperte, leggibile in piccolo. **E W**
24. Il secondo font deve essere chiaramente diverso. Due font quasi uguali sembrano un errore. **E**
25. Evita i pesi sottili nell'interfaccia. **E W S**
26. Virgolette curve e puntini di sospensione veri. Grassetto e corsivo con parsimonia, mai insieme. **F**

### Colore

27. Da una tinta sola ricavi chiari, scuri e sfondi cambiando luminosità e saturazione. **E**
28. I colori della palette hanno luminosità diverse, non solo tinte diverse. **H**
29. Neutri tinti con meno del 5% del tuo colore (saturazione HSB), tutti caldi o tutti freddi. **H**
30. Il colore del marchio va su ciò che si clicca, non sui titoli. **W**
31. Scala a 12 gradini con un ruolo per ognuno: 1-2 sfondi, 3-5 componenti (normale, hover, premuto), 6-8 bordi, 9-10 pieni, 11-12 testo. **X**
32. Testo 4,5:1. Campi, icone e bordi che servono a capire 3:1. **W**
33. Riquadro poco diverso dallo sfondo: entro il 7% di luminosità in chiaro, il 12% in scuro. **H**

### Profondità e bordi

34. La luce viene dall'alto: parte alta più chiara, ombra sotto. **E**
35. Ombra: sfocatura doppia della distanza (4 px giù, 8 px di sfocatura). Più l'elemento è vicino, più l'ombra è leggera. **H**
36. Chi sta più vicino è più chiaro, anche in dark mode. **H**
37. In dark mode usa la luminosità per dare profondità, non le ombre. **H**
38. Un solo modo di dare profondità in tutto il prodotto. **H**
39. Il bordo si stacca sia dal riquadro sia dallo sfondo, non sta a metà. **H**
40. Mai due divisioni nette vicine: cambio di sfondo oppure linea. **H**

### Icone, immagini e bottoni

41. Icona accanto al testo un po' più chiara del testo: di natura pesa di più. **H**
42. Misure: 16 px nel testo, 20 nei bottoni, 24 da sola. Stesso tratto per tutte. **S**
43. Testo su foto: velo scuro su tutta l'immagine, sfumatura dal basso, oppure sfocatura sotto il testo. Provalo con la foto più chiara che hai. **E**
44. Bottone: spazio ai lati doppio di quello sopra e sotto, per esempio 12 e 24 px. **H**
45. Tre livelli di bottone: pieno, con bordo o sfondo leggero, solo testo. **S**

### Come ragiona chi usa il prodotto

I principi vengono da [Laws of UX](https://lawsofux.com/), l'applicazione è **nostra**.

46. **Jakob:** le persone si aspettano che funzioni come gli altri prodotti. Sii originale nell'aspetto, non in dove sta il carrello.
47. **Hick:** più scelte, più tempo per decidere. Proponi un'opzione consigliata, se lo è davvero.
48. **Fitts:** ciò che si usa di più è grande e vicino. Ciò che distrugge sta lontano.
49. **Von Restorff:** si ricorda l'elemento diverso. Funziona solo se è uno.
50. **Doherty:** sotto i 400 ms il ritmo non si spezza. Oltre, mostra subito che qualcosa succede.
51. **Peak-end:** si ricordano il momento più intenso e la fine. Cura la schermata di successo.
52. **Goal gradient:** vicino al traguardo si accelera. Mostra un avanzamento vero, mai gonfiato.
53. **Tesler:** parte della complessità resta. Meglio che la gestisca il prodotto, con valori predefiniti sensati.
54. **Riconoscere è più facile che ricordare** ([Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/)): mostra le opzioni e le ultime scelte.

### Dove questi consigli si scontrano

- **Un solo sans neutro** (Dannaway) è il più sicuro per leggere, ma è anche il default dell'AI. Per le app va bene. Per una landing serve più carattere, almeno nei titoli.
- **Ombre:** Hobday le sconsiglia in dark mode, altri usano ombre a più strati. In scuro preferisci superfici più chiare.
- **Grigi con una punta di colore:** utile, ma la tinta crema automatica è già uno slop. Prendi la tinta dal tuo colore.
- **Regole sicure, non leggi.** È lo stesso Hobday a dirlo: se hai un buon motivo, rompile.

## 10. Prove fatte

1 gennaio 2027. Ho costruito due schermate seguendo la versione breve usata dalle skill ([ui-craft.md](../plugins/dev-skills/shared/ui-craft.md)): la landing di un forno e la gestione dei turni di un ristorante. Come controllo ho misurato una [pagina volutamente generica](https://github.com/AntonioCardenas/unmistakable/blob/main/evals/fixtures/slop-landing.html) a 1440 e 375 px.

| Misura | Pagina generica | Forno | Turni |
|---|---|---|---|
| Scroll orizzontale a 375 px | 316 px | 0 | 0 |
| Testi sotto il contrasto AA | 4 | 0 | 0 |
| Testi sotto 12 px | 2 | 0 | 0 |
| Errori JavaScript | 0 | 0 | 0 |

Form vuoto, totale, annulla, filtro nell'URL, Indietro e zoom 200% funzionano. Guardando gli screenshot sono emersi tre problemi che le regole non coprivano, ora aggiunti: font dichiarato ma assente, grafico senza ore, landing corretta ma spoglia senza una foto vera.

### Confronto alla cieca

Quattro agenti Sonnet hanno ricevuto gli stessi due incarichi, due con le regole e due senza: otto pagine. Tre giudici hanno visto solo gli screenshot, con lettere casuali.

| Posizione media su 4 (1 è la migliore) | Con regole | Senza regole |
|---|---|---|
| Landing del forno | 2,0 | 3,0 |
| Schermata dei turni | 2,5 | 2,5 |

| Turni, provata nel browser | Con regole | Senza regole |
|---|---|---|
| Il filtro va nell'URL | 2 su 2 | 0 su 2 |
| Il turno assegnato resta dopo la ricarica | 2 su 2 | 0 su 2 |
| Orari di esempio dichiarati | 2 su 2 | 1 su 2 |

- La pagina migliore di entrambi gli incarichi aveva le regole, per tutti e tre i giudici. Ma anche l'ultima dei turni le aveva.
- Anche le pagine senza regole erano curate: niente viola, emoji o numeri inventati. I giudici hanno trovato le differenze piccole.
- Le regole non hanno evitato quattro errori: un titolo che prometteva la consegna a casa, il turno più urgente messo per secondo, testi sotto 12 px su mobile e quattro landing tutte blu notte e ambra.

Dopo aver corretto le regole, due agenti nuovi hanno rifatto gli incarichi: nessuno dei quattro errori è tornato.

**Limiti.** Campione piccolo, un solo modello e giudici AI, non persone. Le ultime quattro pagine le ha controllate chi ha scritto le regole, non i giudici.

## Versione corta da incollare

```text
Le scelte dell'utente e il design system esistente vincono su queste regole.

Prima di scrivere codice: di' che prodotto è, chi lo usa, il compito della schermata.
Proponi 4-6 colori con un ruolo, 1-2 font e un solo elemento memorabile, presi dal mondo
del prodotto. Se lo stesso piano andrebbe bene per un altro prodotto, cambialo.

Evita, salvo un motivo preciso legato al prodotto:
- gradienti viola/blu, testo in gradiente, bagliori, glass ovunque
- le fughe dal viola: crema + serif + terracotta, nero + verde acido, smeraldo, blu ardesia
- tre card con icona in fila, bento vuoti, card dentro card, bordi e divisori superflui
- pillole ed eyebrow sopra i titoli, sparkle, emoji come icone, pallini pulsanti, sezioni numerate
- una parola in corsivo nel titolo, mono decorativo, sottotitoli maiuscoli
- font di default dell'AI: Inter, Geist, Space Grotesk, Instrument Serif, Playfair, Fraunces
- dissolvenza allo scroll su tutto, marquee, effetti che seguono il cursore
- recensioni, numeri, loghi o dashboard inventati
- "non è X, è Y", frasi di due parole, lineette ovunque, parole vuote, bottoni vaghi
- griglie di linee sullo sfondo, icona in un quadratino sopra ogni titolo, file di grandi numeri
- scroll bloccato, informazioni solo in hover, contenuto invisibile se l'animazione non parte
- resti di template: favicon, titolo, badge del builder, link morti, lorem ipsum

Fai sempre:
- una sola azione primaria per schermata, un solo accento, un numero o elemento protagonista
- raggruppa con lo spazio (multipli di 4); raggio esterno = interno + padding
- testo a sinistra, contrasto AA, testo minimo 12px, input 16px, tocco 44px
- bottoni con verbo + oggetto; etichette sempre visibili; errori che dicono cosa fare
- stati: vuoto, caricamento, errore, successo, disabilitato, focus
- ogni numero con un confronto; contenuti e prodotto veri
- movimento breve (<300ms), interrompibile, dall'elemento che lo apre, con reduced-motion
- filtri e schede nell'URL, indietro che funziona, incolla mai bloccato, focus sul primo errore
- prova con testi lunghissimi, zero dati, schermo piccolo e larghissimo
- usa il design system esistente prima di creare componenti nuovi
- rifiutare facile quanto accettare; niente timer finti, costi nascosti o scarsità inventata
- stesso nome per l'azione dal bottone al messaggio finale

Per farlo bello:
- disegna in scala di grigi, poi aggiungi il colore; parti con troppo spazio e toglilo
- tre livelli di gerarchia, dati da peso e colore del testo oltre che dalla dimensione
- spazi 4 8 12 16 24 32 48 64 96; testo 12 14 16 20 24 32 48; righe di circa 70 caratteri
- neutri tinti del colore del prodotto, tutti caldi o tutti freddi; accento solo su ciò che si clicca
- un solo modo di dare profondità; in scuro superfici più chiare, non ombre
- icone dello stesso tratto, un po' più chiare del testo; bottoni con lati doppi (12 e 24 px)
- una cosa che solo questo prodotto può mostrare

Prima di finire: guarda gli screenshot a 375, 768 e 1440 px, usa solo la tastiera, prova zoom
200% e movimento ridotto, controlla la console, poi togli almeno una decorazione inutile.
Se il design è già intenzionale, non inventare problemi.
```

## Liste «top N» di partenza

| Lista | Reel |
|---|---|
| 21 indicatori di AI slop | [Charles](https://www.instagram.com/reel/DhiXu2exrlG/) |
| 20 segni di design AI | [Charles](https://www.instagram.com/reel/DgslyvPszKp/) |
| 20 segni, prima versione | [Charles](https://www.instagram.com/reel/Df-NL06GZMj/) |
| 30 motivi per cui il sito sembra vibecoded | [Niki](https://www.instagram.com/reel/DfX3LIIIvub/) |
| 12 motivi, sulle immagini | [Niki](https://www.instagram.com/reel/Df-kaaNohuE/) |
| 20 modi per togliere lo slop | [Charles](https://www.instagram.com/reel/DfcnAJFhAa1/) |
| 10 consigli sottovalutati | [Charles](https://www.instagram.com/reel/Dg5ThLByVmU/) |
| 20 consigli pratici di design | [Charles](https://www.instagram.com/reel/DgIYTG0xNrM/) |
| 17 rifiniture | [Charles](https://www.instagram.com/reel/Dg2mDu4Rx75/) |
| 20 regole di animazione | [Charles](https://www.instagram.com/reel/Df8UjJyjg4F/) |
| 13 animazioni | [Niki](https://www.instagram.com/reel/DhbYXXMIKDS/) |
| 10 regole mobile | [Charles](https://www.instagram.com/reel/Df5BJdDxpDX/) |
| 10 regole per la UI | [Charles](https://www.instagram.com/reel/DgQVFa-RMeZ/) |
| 10 modi per un'app veloce | [Luigi](https://www.instagram.com/reel/Dgp0Ft2hUt1/) |
| 34 parole da testo AI | [Charles](https://www.instagram.com/reel/DgVP9qRSaJH/) |
| Font da usare e da evitare | [Charles](https://www.instagram.com/reel/DfuhpYpxM96/), [Niki](https://www.instagram.com/reel/DfxvSqEITl-/) |
| Form di Revolut (il post singolo) | [Zander](https://www.instagram.com/reel/Db8J5z5Oy8-/) |

## Copertura

| Account | Reel trovati | Trascritti |
|---|---|---|
| Charles | 432 | 432 |
| Luigi | 114 | 114 |
| Niki | 111 | 111 |
| Zander | 509 | 164 |

Di Zander sono state raccolte tutte le didascalie, ma trascritti solo i reel sulla UI: gli altri sono soprattutto tutorial di Figma, portfolio, lavoro e sponsor. Le trascrizioni sono automatiche. I fotogrammi sono stati guardati solo per alcune liste, quindi un dettaglio mostrato a schermo e mai detto a voce può mancare.
