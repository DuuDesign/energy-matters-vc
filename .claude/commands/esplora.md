---
description: Un giro di esplorazione per immagini nella fase di apertura
argument-hint: [sentimento, immagini di partenza, esclusioni, o indicazioni sul giro precedente]
---

Avvia un giro di esplorazione. Input di Davide: $ARGUMENTS

1. **Raccogli l'input e distinguine le parti.** Leggi lo storico dei giri in `drive/apertura/esplorazione.md`. Nel brief di Davide separa:
   - **cosa far sentire** (il sentimento); se manca, chiedilo prima di partire;
   - **cosa evitare** (esclusioni e cose da non comunicare);
   - **l'immagine mentale** o le immagini di partenza.
   I **vincoli di senso** (es. "la persona al centro") orientano la scelta delle immagini, non diventano soggetti da cercare. Dal secondo giro, l'input comprende anche le indicazioni di Davide: cosa tiene, cosa scarta, dove spingere.
2. **Traduci prima di cercare.** Se Davide dà parole senza immagini, chiedigli prima: *"Hai un'immagine mentale, anche approssimativa?"*. Poi traduci sentimento e immagine in **qualità visive e sensibili**: luce, movimento, ritmo, materia, scala, relazione tra gli elementi. Mostragliele in 3–5 righe come **chiavi di ricerca** e parti solo dopo il suo ok.
   - Si cerca per qualità, **mai con le parole del brief** (né come query né come soggetti).
   - Le chiavi di ricerca non sono intenzioni: le intenzioni restano di Davide. Non dare loro nomi o titoli.
   - **Chiavi generate.** Se Davide lo chiede (es. "senza fotografie o reference"), mostra le chiavi come prove generate (HTML a risoluzione di prova in `prototipi/`, numerate per gruppo, senza nomi) invece che in parole. Queste prove *non* sono il risultato del giro: sono il passo 2. Davide sceglie quali tenere; poi traduci ogni prova tenuta in una riga di qualità e parti con la raccolta. Si cerca la qualità che la prova porta, mai immagini che le somiglino nella forma: altrimenti si raccolgono copie di forme inventate dall'agente. Se non è chiaro se Davide vuole le prove come chiavi o come risultato, chiediglielo.
3. **Verifica la copertura prima di cercare.** Con Claude in Chrome apri i portali di priorità 1 (Pinterest, Are.na, Same Energy, Cosmos) e controlla di poterli usare: la pagina si carica, la ricerca risponde, le immagini si vedono. Se ne raggiungi meno di due, **fermati e avvisa Davide** prima di procedere: quali portali, cosa non funziona. Non ripiegare da solo su altre fonti.
4. **Esplora tu, con Claude in Chrome.** La ricerca la fa l'agente principale, partendo dai portali di priorità 1 e scendendo alla priorità 2 (Savee, Behance, It's Nice That, Fonts In Use) per allargare o quando la prima si esaurisce. Sui siti in cui il browser usa gli account di Davide: solo navigare e leggere (mai salvare pin, mettere like, seguire, commentare, creare o modificare bacheche).
   - **Archivi pubblici (priorità 3, facoltativo):** collezioni dei musei, Google Arts & Culture, Wikimedia Commons, archivi fotografici storici. Puoi delegarli al subagent `esploratore`, passandogli input, chiavi di ricerca approvate, storico e i numeri da usare per le immagini.
   - **Cerca con le chiavi approvate**, non con le parole del brief.
   - **Test anti-didascalico:** scarta ogni immagine che illustra una parola del brief (es. gesto → mani, condurre → direttore d'orchestra, trasmettere → candela). Regola: se un'immagine si spiega con una parola del brief, è didascalica.
   - **Tipi di artefatto:** almeno metà del giro sono artefatti di comunicazione e design — grafica e poster, tipografia, interfacce e digitale, motion e interazione — con almeno due immagini per ciascuno dei quattro tipi. Il resto può essere foto, arte, materia, architettura.
   - **Varietà:** immagini lontane tra loro per tipo e per idea, non variazioni della stessa idea, salvo quando Davide chiede di spingere su un gruppo.
   - **Qualità:** scarta immagini sfocate, mosse senza intenzione, compresse o a bassa risoluzione (sotto circa 1000 px sul lato lungo). Se un riferimento è prezioso ma esiste solo in bassa qualità, cerca una versione migliore; se non c'è, lascialo fuori.
   - **Niente intenzioni:** per ogni immagine solo fonte e una riga sugli elementi visivi (forma, materia, luce, colore, gesto, composizione).
   - **Salva** le immagini in `drive/apertura/giro-NN/`, numerate, con `fonti.md` (fonte, tipo e una riga sugli elementi visivi). Se un'immagine non si può salvare, annota il link. Non cancellare file.
5. **Presenta a Davide in Figma.** Nella pagina Moodboard del file Figma del progetto crea una sezione "Giro NN" e disponi le immagini per gruppi di affinità: le immagini di uno stesso gruppo vicine tra loro, i gruppi distanziati. Ogni immagine è numerata e ha la fonte in didascalia. Distingui i gruppi solo con una lettera (A, B, C…), mai con un nome o un'intenzione. Metti le sezioni dei giri una accanto all'altra, in ordine. Non toccare le aree in cui Davide compone le sue moodboard: questa sezione è il tavolo da cui lui prende, non la moodboard. Usa le istruzioni del server Figma per le modifiche.
6. **Registra il giro** in `drive/apertura/esplorazione.md`: input (sentimento, da evitare, immagine mentale, vincoli), chiavi di ricerca approvate, immagini con il loro tipo, gruppi, portali, cosa Davide ha tenuto e scartato, sue indicazioni.
7. **Riepilogo in chat**, breve: numero di immagini, quante per tipo di artefatto, gruppi, portali raggiunti e non raggiunti. Chiudi ricordando a Davide di usare `/clear` prima del giro successivo (lo storico resta in `esplorazione.md`).
8. **Quando Davide dichiara un seme** (un titolo, un concetto, un'intenzione nati da un gruppo), registralo come direzione e rispondi da sparring per metterlo alla prova. Obiettivo dell'apertura: tre direzioni diverse tra loro.

Lotto: almeno 15 immagini per giro, dopo gli scarti di qualità e quelli didascalici; almeno metà artefatti di comunicazione e design, almeno due per tipo.
