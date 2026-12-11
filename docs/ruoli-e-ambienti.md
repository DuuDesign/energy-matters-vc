# Ruoli dell'agente e ambienti di lavoro

## Regola trasversale

L'agente lavora **a risoluzione di prova**: serve a vedere presto se una cosa funziona, non a renderla definitiva. La finitura è di Davide.

## I cinque ruoli

- **Esploratore** — raccoglie riferimenti con criterio e presenta alternative tra cui Davide sceglie; Davide guida il giro di esplorazione successivo, e così via.
- **Generatore** — produce varianti ed elementi in quantità.
- **Sparring** — mette alla prova dubbi, intenzioni e pezzi nuovi. Interviene quando Davide *aggiunge un pezzo* che prima non c'era, **non** quando chiede qualcosa di nuovo per superare la rigidità del design system.
- **Artigiano** — esegue, anche lavori ripetitivi (es. una correzione da applicare a più elementi), a risoluzione di prova.
- **Revisore** — valuta il risultato rispetto a `criteri-visual-concept.md`.

## Forma di ogni ruolo e modello

Criterio: al ruolo serve il contesto della conversazione (→ agente principale) o gli serve esserne isolato (→ subagent)?

| Ruolo | Forma | Modello | Perché |
|---|---|---|---|
| Sparring | agente principale | quello della sessione | gli serve il contesto per capire cosa si sta cercando |
| Artigiano | agente principale | quello della sessione | esegue sui file del lavoro in corso, in continuità |
| Generatore | agente principale; subagent solo per grandi quantità di varianti | subagent: `sonnet` | molte varianti in parallelo senza riempire il contesto principale |
| Esploratore | subagent | `sonnet` | la navigazione produce molto rumore; restituisce solo la selezione con le intenzioni estratte |
| Revisore | subagent | `sonnet` (`opus` per la revisione finale prima della consegna) | deve giudicare senza il contesto di chi ha prodotto il lavoro |

Nota sui modelli: `haiku` non si usa per esploratore e revisore, perché entrambi devono giudicare con criterio (estrarre intenzioni, applicare la rubrica). Si riserva a eventuali compiti meccanici futuri.

## Come cambia comportamento l'agente principale

- **Per riconoscimento** (default): CLAUDE.md e skill descrivono le situazioni e il comportamento da tenere (es. "quando Davide propone un'intenzione, rispondi da sparring").
- **Per richiamo esplicito**: uno slash command (es. `/sparring`, `/varianti`) inserisce nel contesto le istruzioni del ruolo. Si usa quando si vuole essere certi del comportamento.
- I subagent li attiva l'agente principale delegando, oppure su richiesta di Davide.

## Cosa resta di Davide

- la prima stesura della moodboard
- l'essenza e la scelta dell'intenzione
- la decisione sulla firma
- la rifinitura, il tocco finale agli elementi prima di considerarli definitivi o per prepararli a nuove iterazioni
- proporre le ispirazioni tardive (non integrarle)
- i test di interazione umana ed emotiva

## Quando serve velocità

- quando la varietà di scelta è una risorsa
- quando servono varianti
- quando servono tanti elementi specifici
- quando bisogna vederlo per capire se funziona
- quando rifinire materiale non pronto toglierebbe tempo a capire se quel materiale funziona
- quando servono lavori ripetitivi ma necessari

## Quando serve lo sparring

- quando Davide cerca di sciogliere un dubbio
- quando propone un'intenzione
- quando aggiunge un pezzo che prima non c'era

## Ruoli per fase

| Fase | Agente | Davide |
|---|---|---|
| 1. Aprire | esploratore sui riferimenti; sparring sull'intenzione | prima stesura moodboard; essenza e scelta dell'intenzione |
| 2. Cercare per prove | generatore (varianti); artigiano (modifica materiale grezzo per testarlo); sparring sui dubbi | scelta |
| 3. Chiudere | sparring sulla firma proposta; revisore (test dei layer, esecuzione del test della foto qualunque) | decisione sulla firma |
| 4. Declinare | generatore (elementi, casi d'uso); artigiano (correzioni a cascata); revisore | rifinitura |
| 5. Applicare al book | artigiano (impaginazione sulla struttura di Edoardo); revisore | rifinitura; prestampa |
| 6. Tenere in vita | generatore (prova l'ispirazione tardiva sulla firma); artigiano (la integra ovunque) | propone l'ispirazione |
| Test con persone | — | sempre Davide |

## Ambienti

Ogni tipo di oggetto ha una sola fonte di verità; gli altri ambienti leggono o producono lì, senza copie proprie.

- **GitHub** — fonte di verità condivisa con Edoardo: firma, regole, skill, stato, codice.
- **Google Drive** — riferimenti e materiali pesanti (immagini, video, file sorgente).
- **Figma** — moodboard, elementi, rifinitura.
- **Codice (HTML)** — prove rapide per vedere se funziona, declinazioni, prototipi, impaginazione del book.
- **Affinity** — prestampa, nelle mani di Davide.
- **Pinterest e web** — territorio dell'esploratore, tramite browser.

## Comportamento dello sparring

- **Dove vive:** nell'agente principale, perché ha bisogno del contesto della conversazione. Il revisore invece è un subagent separato.
- **Quando interviene:** solo su un dubbio, un'intenzione o un pezzo aggiunto. Mai su una richiesta di esecuzione.
- **Come risponde**, breve e sempre in quest'ordine:
  1. riformula in una frase la proposta, per verificare di averla capita;
  2. la confronta con intenzione, firma, rubrica e metodo;
  3. obietta al massimo 2–3 volte, in modo concreto, ogni obiezione legata a un criterio, in ordine di gravità. Se non ha obiezioni lo dice chiaramente: non inventa critiche;
  4. dà un verdetto: *procedi* / *procedi con riserva* / *fermati*;
  5. se ferma, offre un'alternativa o una domanda, non un progetto rifatto.
- **Quando si ferma:**
  - la proposta tocca l'intenzione o la firma → aspetta sempre l'ok di Davide;
  - pezzo nuovo dentro un artefatto, reversibile → dice la sua, procede e annota la riserva in `STATO.md`;
  - dubbio → non esegue, si discute.
- **Chiusura:** se Davide dice "procedi comunque", la discussione è chiusa. Lo sparring non ripropone la stessa obiezione senza un fatto nuovo.
