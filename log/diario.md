# Diario

Una voce per sessione, aggiunta da `/chiudi`. Si aggiunge in fondo e non si riscrive mai.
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
