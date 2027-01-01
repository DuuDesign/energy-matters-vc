# Diario

Una voce per sessione, aggiunta da `/chiudi`, e una per ogni giro di esplorazione, aggiunta da `/esplora` alla fine del giro. Si aggiunge in fondo e non si riscrive mai.
La traccia automatica delle chiamate è in `traccia.log` (non versionata).

## 2026-12-12 — aprire — giro 01 di /esplora e primo ratchet della prova sul campo
- **Fatto:** giro 01 sul concetto di propagazione (subagent `esploratore`): 19 immagini in 5 gruppi (A–E), sezione "Giro 01" nella pagina Moodboard di Figma, registro in `drive/apertura/esplorazione.md`. Poi correzione dell'harness su indicazione di Davide.
- **Decisioni di Davide:** nessuna sul giro (tenute e scarti ancora da indicare).
- **Correzioni di Davide — primo ratchet della prova sul campo:**
  - *Cosa non andava:* il subagent ha lavorato senza browser, solo su Wikimedia Commons; nessun portale di priorità 1 o 2 raggiunto, lotto sbilanciato su fisica e archivio storico; due immagini sfocate o di bassa qualità (08, 18); un blocco sul percorso Drive con l'email aggirato con un glob invece di essere segnalato.
  - *Cosa ha voluto:* (1) l'esplorazione la fa l'agente principale con Claude in Chrome sui portali di priorità 1 e 2; il subagent `esploratore` resta facoltativo, solo per gli archivi pubblici (priorità 3); dopo ogni giro si ricorda `/clear`. (2) Prima di produrre un giro si verifica di raggiungere i portali di priorità 1: con meno di due ci si ferma e si avvisa. (3) Si scartano immagini sfocate o a bassa risoluzione. (4) Un blocco o una protezione non si aggira: si segnala (regola in CLAUDE.md). (5) Collegamento simbolico `drive/` alla cartella Drive, non versionato, usato in tutti i file dell'harness al posto del percorso completo.
  - *File toccati:* `.claude/commands/esplora.md`, `.claude/agents/esploratore.md`, `docs/ruoli-e-ambienti.md`, `CLAUDE.md`, `.gitignore`.
- **Limiti:** la soglia di bassa risoluzione (circa 1000 px sul lato lungo) l'ho scelta io: da confermare. `.claude/settings.local.json` tiene ancora il percorso completo come cartella aggiuntiva, perché serve ai permessi; non è versionato.
- **Candidati ratchet:** nessuno oltre quelli applicati.

## 2026-12-12 — aprire — correzione di /esplora dopo il giro 02
- **Fatto:** correzione dell'harness su indicazione di Davide, dopo il giro 02 (16 immagini, sezione "Giro 02" in Figma).
- **Correzioni di Davide — secondo ratchet della prova sul campo:**
  - *Cosa non andava:* brief solo a parole cercato con quelle stesse parole; immagini didascaliche (gesto → mani, condurre → direttore, trasmettere → candela); il vincolo "la persona al centro" trattato come soggetto; quasi solo foto e installazioni, poca grafica e tipografia, quasi niente interfacce e motion.
  - *Cosa ha voluto:* (1) traduzione prima della ricerca: se mancano immagini, chiedere "Hai un'immagine mentale, anche approssimativa?", tradurre sentimento e immagine in qualità visive e sensibili, mostrarle in 3–5 righe come chiavi di ricerca e partire solo dopo l'ok; mai cercare con le parole del brief; le chiavi non sono intenzioni. (2) Test anti-didascalico: se un'immagine si spiega con una parola del brief, si scarta. (3) Nel brief si distinguono cosa far sentire, cosa evitare e immagine mentale; i vincoli di senso orientano, non diventano soggetti. (4) Almeno metà di ogni giro sono artefatti di comunicazione e design (grafica e poster, tipografia, interfacce e digitale, motion e interazione), almeno due per tipo.
  - *File toccati:* `.claude/commands/esplora.md`, `.claude/agents/esploratore.md`, `.claude/skills/visual-concept/SKILL.md` (episodio "Il giro che illustrava il brief").
- **Limiti:** tenute e scarti del giro 02 non ancora indicati da Davide in `esplorazione.md`.
- **Candidati ratchet:** nessuno oltre quelli applicati.

## 2026-12-12 — aprire — giro 03 di /esplora (voce recuperata da `esplorazione.md`)
- **Input:** stesso brief del giro 02 (un gesto semplice che crea a cascata effetti positivi; la persona al centro); niente letteralità, niente fondo nero.
- **Partenza:** le prove generate tenute nel giro 02 (A2, B1, C1, D1), tradotte in quattro chiavi; query testuali, tra cui "staggered repetition poster typography", "parallel offset lines curve poster white", "highlighted letters typography", "hardware dial interface light".
- **Immagini:** 15 in 5 gruppi (A–E): 6 grafica e poster, 5 tipografia, 2 interfacce/prodotto, 0 motion, 2 foto.
- **Portali:** usati Pinterest e Cosmos; Behance raggiunto senza immagini tenute.
- **Verifica a metà giro:** non prevista allora.
- **Tenute e scarti:** da indicare.

## 2026-12-12 — aprire — giro 04 di /esplora (voce recuperata da `esplorazione.md`)
- **Input:** seme "energia nelle tue mani"; un'esperienza potente ma alla tua portata. Da evitare: mani con sfere o lampadine, stock dell'energia, sfere degli assistenti AI, glassmorphism; le mani sono il senso, non il soggetto.
- **Partenza:** immagine mentale (un oggetto trasparente con un gradiente radiante dentro) e frame "References" in Figma (node 31:57), non usato come punto di partenza; query testuali che ricalcavano la descrizione e nomi di artisti (es. "cast resin sculpture translucent gradient", "translucent product design light object", "Olafur Eliasson colour glass light white").
- **Immagini:** 73 in 8 gruppi (A–H): 34 artefatti di comunicazione e design (7 grafica e poster, 5 tipografia, 5 interfacce e web, 4 motion come fotogrammi, 8 editoria, 5 packaging), 39 materia, oggetti, light art, architettura e foto.
- **Portali:** usati Pinterest e Cosmos; raggiunti senza immagini tenute Are.na, Same Energy, Behance, It's Nice That.
- **Verifica a metà giro:** non prevista allora.
- **Tenute e scarti:** tenute 06, 09, 28, 40, 58, 70; la 70 per il senso di tranquillità e ordine che restituisce. Il giro ha portato alla correzione "Il giro che cercava la descrizione".

## 2026-12-12 — aprire — giro 05 di /esplora
- **Input:** tranquillità e ordine, e insieme un'esperienza potente ma alla tua portata. Chiave 2 riscritta da Davide: contrasto tra forme indefinite con gradiente e forme definite di contenimento in monoline nera.
- **Partenza:** tenute del giro 04 (06, 09, 28, 40, 58, 70) e frame "References" in Figma (node 31:57); dopo la verifica, le tenute 05 e 08 del primo lotto. Solo ricerca per somiglianza visiva (Cosmos da immagine caricata, Same Energy, pin simili di Pinterest); nessuna query testuale decisiva.
- **Immagini:** 25 in due lotti. Primo lotto 10 (A–D); dopo la verifica 15 (E–I): 2 interfacce, 2 tipografia, 5 editoria, 4 stampa e grafica, 1 packaging, 0 motion.
- **Portali:** usati Cosmos e Pinterest; Same Energy raggiunto senza immagini tenute; Are.na verificato, non usato.
- **Verifica a metà giro:** Davide tiene solo 05 e 08 e chiede di correggere la rotta; il secondo lotto riparte da quelle due.
- **Tenute e scarti:** primo lotto: tenute 05 e 08, scartate le altre otto; 11–25 da indicare.

## 2026-12-12 — aprire — correzione di /esplora dopo i giri 04 e 05
- **Fatto:** autodiagnosi sui giri 04 e 05 confrontati con il frame References, poi correzione dell'harness su indicazione di Davide.
- **Correzioni di Davide — terzo ratchet della prova sul campo:**
  - *Cosa non andava:* nessuna immagine dei giri 04 e 05 reggeva accanto alle references; lo scopo, arricchirle, è mancato. Chiavi tradotte in qualità generiche; "lontano da AI e glassmorphism" letto come "lontano dal digitale"; il giro 05 ripartito dalle tenute del 04 con la sola somiglianza visiva; quote, soglia dei 1000 px, divieto di seguire gli autori e Sonnet hanno spinto verso immagini sicure e medie.
  - *Cosa ha voluto:* (1) ogni giro riparte dal frame References, le tenute vengono dopo; (2) le chiavi sono le righe di Davide su cosa conta in ciascuna reference (nuova sezione in `esplorazione.md`); (3) si seguono gli autori delle references, la somiglianza visiva è di supporto, il testo l'ultima risorsa; (4) ogni immagine passa il confronto con le references; (5) lotti di circa 10, nessuna quota, verifica dopo circa 5, soglia di risoluzione a circa 600 px; (6) Opus per i giri. Le esclusioni riguardano i soggetti, non il linguaggio di resa.
  - *File toccati:* `.claude/commands/esplora.md`, `.claude/agents/esploratore.md`, `.claude/skills/visual-concept/SKILL.md` (episodio "I giri che scendevano dal tetto"), `docs/ruoli-e-ambienti.md`; in Drive, `apertura/esplorazione.md`.
- **Limiti:** impegno alto su Opus consuma di più sul piano Pro; la soglia di 600 px l'ho scelta io. Resta aperta la riserva dello sparring: le references parlano il linguaggio degli assistenti AI, il progetto non si presenta mai come un aiutante.
- **Candidati ratchet:** nessuno oltre quelli applicati.

## 2026-12-12 — aprire — giro 06 di /esplora (mini giro sui premi)
- **Input:** rendere presente, tangibile e caldo qualcosa senza forma, concentrando l'attenzione senza imporsi; intenzione da rubare sul piano comunicativo, non formale. Fonti: raccoglitori di premi. Filtro scelto da Davide: solo l'intenzione, niente confronto con le references.
- **Partenza:** nessuna reference; elenchi dei premi più alti (D&AD Black Pencil, Red Dot Grand Prix Brands & Communication, One Show Best of Discipline 2026, iF Gold). Nessuna query testuale.
- **Immagini:** 5 soluzioni in 3 gruppi (A–C): tipografia/interfaccia, sound identity, installazione di luce e suono, prodotto, oggetto/servizio.
- **Portali:** usati D&AD e Red Dot; One Show raggiunto poi bloccato da Cloudflare (non aggirato); iF raggiunto senza progetti tenuti.
- **Verifica a metà giro:** lotto di 5, la presentazione fa da verifica.
- **Tenute e scarti:** da indicare.

## 2026-12-12 — aprire — l'apertura passa a Davide
- **Fatto:** su indicazione di Davide, la fase di apertura la gestisce Davide da solo; l'agente interviene solo se lui lo chiede esplicitamente (per esempio con `/esplora` o `/sparring`).
- **Motivo:** dopo cinque giri di `/esplora`, i riferimenti di Davide restavano migliori di quelli trovati dall'agente.
- **File toccati:** `docs/ruoli-e-ambienti.md` (ruolo dell'esploratore, ruoli per fase, autonomia, cosa resta di Davide, comando `/esplora`), `.claude/skills/visual-concept/SKILL.md` (Fase 1 — Aprire).
- **Candidati ratchet:** nessuno.

## 2026-12-13 — aprire — studio billboard OOH "L'energia è nelle tue mani" e revisione
- **Fatto:** letta da Figma (get_metadata, download_assets, sola lettura) la foto a sinistra del frame References ("image 8", render di figura luminosa); costruito in HTML un manifesto verticale 120×175 con titolo "L'energia è nelle tue mani." e "mani" in corsivo corallo (`prototipi/billboard-mani/`, verificato nel browser). Lanciata `/revisione` con il subagent `revisore`: screenshot con Chrome headless, sei pill in `revisioni/billboard-mani-revisione-01.png`. Verdetto: non passa.
- **Decisioni di Davide:** studio richiesto su sua indicazione esplicita; scelta di passare alla revisione. Direzione di REV 01 non ancora decisa.
- **Correzioni di Davide:** nessuna.
- **Limiti:** colore d'accento stimato a occhio dall'immagine (nessuna libreria per campionarlo); foto a bassa risoluzione (736×1308); coordinate delle pill del revisore approssimate, riposizionate a occhio; creato `.claude/launch.json` per l'anteprima (non committato); un comando di pulizia dei file è stato negato e non ritentato (resta `foto.png`, `raw2.png` inutilizzati).
- **Candidati ratchet:** studi dalle references: dichiarare prima cosa mostra davvero l'immagine (qui la luce sta in testa e nel ventre, non nelle mani) e verificare che titolo e visual dicano la stessa cosa; contrasto di valore, non solo di tinta, per la parola in accento.

## 2027-01-01 — migrazione al design system
- **Fatto:** predisposto branch autonomo con contesto aggiornato post-sfere, mandato, ruoli, regole domestiche, repertorio di feedback, registro decisionale, reference, kit di contenuti reali, metodo e rubriche aggiornati; fase di esplorazione generalista archiviata.
- **Decisioni:** ripartire dalla mood esistente, lavorare verso un design system operativo; nomenclatura, firma, form factor e art direction non decisi. Forma/interazione dettagliata sospese. Main preservato.
- **Correzioni:** separata funzione del servizio da interfaccia; rimosso blocco di lettura del contesto tipico di "aprire"; chiusura sessione non causa più push automatico; log locale ridotto a soli nomi degli strumenti.
- **Limiti:** integrazioni Figma/Drive non verificate dal computer di Davide; nessuna modifica alle moodboard; nessun asset finale né componente approvato. Contesto sintetizzato dalle decisioni disponibili e da verificare in caso di discrepanza con i Jam.
- **Candidati ratchet:** nessuno promosso a firma; verificare la tenuta su stati operativi/materiali, non solo su poster hero.
