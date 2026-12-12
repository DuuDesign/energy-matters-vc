---
description: Un giro di esplorazione per immagini nella fase di apertura
argument-hint: [sentimento, immagini di partenza, esclusioni, o indicazioni sul giro precedente]
---

Avvia un giro di esplorazione. Input di Davide: $ARGUMENTS

0. **Un giro per sessione.** All'inizio consiglia a Davide di lavorare con Sonnet e impegno medio (`/model sonnet`, `/effort medium`): il giro è raccolta e confronto visivo, non decisione. Alla fine gli ricordi `/clear` (passo 9).
1. **Raccogli l'input e distinguine le parti.** Leggi lo storico dei giri in `drive/apertura/esplorazione.md`. Nel brief di Davide separa:
   - **cosa far sentire** (il sentimento); se manca, chiedilo prima di partire;
   - **cosa evitare** (esclusioni e cose da non comunicare);
   - **le immagini di partenza**: le immagini che Davide ha tenuto nei giri precedenti e i riferimenti che ha messo (es. un frame in Figma), più l'eventuale immagine mentale.
   I **vincoli di senso** (es. "la persona al centro") orientano la scelta delle immagini, non diventano soggetti da cercare. Dal secondo giro, l'input comprende anche le indicazioni di Davide: cosa tiene, cosa scarta, dove spingere.
2. **Traduci prima di cercare.** Se Davide dà parole senza immagini, chiedigli prima: *"Hai un'immagine mentale, anche approssimativa?"*. Poi traduci sentimento e immagine in **qualità visive e sensibili**: luce, movimento, ritmo, materia, scala, relazione tra gli elementi. Mostragliele in 3–5 righe come **chiavi di ricerca** e parti solo dopo il suo ok.
   - Le chiavi servono a **scegliere e scartare** le immagini, non a scrivere le query (vedi passo 4).
   - Le chiavi non sono intenzioni: le intenzioni restano di Davide. Non dare loro nomi o titoli.
   - **Chiavi generate.** Se Davide lo chiede (es. "senza fotografie o reference"), mostra le chiavi come prove generate (HTML a risoluzione di prova in `prototipi/`, numerate per gruppo, senza nomi) invece che in parole. Queste prove *non* sono il risultato del giro: sono il passo 2. Davide sceglie quali tenere; poi traduci ogni prova tenuta in una riga di qualità e parti con la raccolta. Si cerca la qualità che la prova porta, mai immagini che le somiglino nella forma: altrimenti si raccolgono copie di forme inventate dall'agente. Se non è chiaro se Davide vuole le prove come chiavi o come risultato, chiediglielo.
3. **Verifica la copertura prima di cercare.** Con Claude in Chrome apri i portali di priorità 1 (Pinterest, Are.na, Same Energy, Cosmos) e controlla di poterli usare: la pagina si carica, la ricerca risponde, le immagini si vedono. Se ne raggiungi meno di due, **fermati e avvisa Davide** prima di procedere: quali portali, cosa non funziona. Non ripiegare da solo su altre fonti.
4. **Esplora tu, con Claude in Chrome, per affinità visiva.** La ricerca la fa l'agente principale, partendo dai portali di priorità 1 e scendendo alla priorità 2 (Savee, Behance, It's Nice That, Fonts In Use) per allargare o quando la prima si esaurisce. Sui siti in cui il browser usa gli account di Davide: solo navigare e leggere (mai salvare pin, mettere like, seguire, commentare, creare o modificare bacheche).
   - **Si parte dalle immagini.** Se ci sono immagini di partenza (tenute nei giri precedenti o riferimenti di Davide), il giro parte da quelle: per ciascuna usa la ricerca per somiglianza visiva — Same Energy a partire da un'immagine, la ricerca visiva e i "pin simili" di Pinterest, gli elementi correlati di Cosmos e Are.na — e segui le affinità di immagine in immagine.
   - **La ricerca testuale è solo di supporto**: per aprire un filone quando mancano immagini di partenza o quando le affinità si esauriscono. Le query **non ricalcano la descrizione del brief né le chiavi di ricerca**: usano parole di contesto, territorio o sentimento, non dell'oggetto descritto (se l'immagine mentale è "un oggetto trasparente con un gradiente dentro", non si cerca "translucent gradient object").
   - **Non cercare per nome** artisti, designer o autori, salvo richiesta di Davide.
   - **Archivi pubblici (priorità 3, facoltativo):** collezioni dei musei, Google Arts & Culture, Wikimedia Commons, archivi fotografici storici. Puoi delegarli al subagent `esploratore`, passandogli input, immagini di partenza, chiavi approvate, storico e i numeri da usare per le immagini.
   - **Test anti-didascalico:** scarta ogni immagine che illustra una parola del brief (es. gesto → mani, condurre → direttore d'orchestra, trasmettere → candela). Regola: se un'immagine si spiega con una parola del brief, è didascalica.
   - **Tipi di artefatto:** almeno metà del giro sono artefatti di comunicazione e design — grafica e poster, tipografia, interfacce e digitale, motion e interazione — con almeno due immagini per ciascuno dei quattro tipi. Il resto può essere foto, arte, materia, architettura.
   - **Varietà:** immagini lontane tra loro per tipo e per idea, non variazioni della stessa idea, salvo quando Davide chiede di spingere su un gruppo.
   - **Qualità:** scarta immagini sfocate, mosse senza intenzione, compresse o a bassa risoluzione (sotto circa 1000 px sul lato lungo). Se un riferimento è prezioso ma esiste solo in bassa qualità, cerca una versione migliore; se non c'è, lascialo fuori.
   - **Raccolta leggera:** dalle pagine estrai solo URL dell'immagine, titolo e fonte (con `find`, `read_page` o il testo della pagina). Fai uno screenshot solo quando serve per valutare un'immagine, non per raccogliere dati.
   - **Niente intenzioni:** per ogni immagine solo fonte e una riga sugli elementi visivi (forma, materia, luce, colore, gesto, composizione).
   - **Salva** le immagini in `drive/apertura/giro-NN/`, numerate, con `fonti.md` (fonte, immagine o query da cui è nata, tipo e una riga sugli elementi visivi). Se un'immagine non si può salvare, annota il link. Non cancellare file.
5. **Verifica a metà giro.** Dopo circa 10 immagini fermati: metti il primo lotto nella sezione del giro in Figma (come al passo 6) e chiedi a Davide se **proseguire, correggere la rotta o fermarsi**. Riprendi solo dopo la sua risposta, seguendo le sue correzioni.
6. **Presenta a Davide in Figma.** Nella pagina Moodboard del file Figma del progetto crea una sezione "Giro NN" e disponi le immagini per gruppi di affinità: le immagini di uno stesso gruppo vicine tra loro, i gruppi distanziati. Ogni immagine è numerata e ha la fonte in didascalia. Distingui i gruppi solo con una lettera (A, B, C…), mai con un nome o un'intenzione. Metti le sezioni dei giri una accanto all'altra, in ordine. Non toccare le aree in cui Davide compone le sue moodboard: questa sezione è il tavolo da cui lui prende, non la moodboard. Usa le istruzioni del server Figma per le modifiche.
7. **Registra il giro** in `drive/apertura/esplorazione.md`: input (sentimento, da evitare, immagini di partenza, immagine mentale, vincoli), chiavi di ricerca approvate, immagini con il loro tipo, gruppi, portali, esito della verifica a metà giro, cosa Davide ha tenuto e scartato, sue indicazioni.
8. **Diario.** Aggiungi in fondo a `log/diario.md` la voce del giro, senza aspettare `/chiudi` (solo aggiunta: Edit sull'ultima riga o Bash con `>>`, mai Write). Formato:
   ```
   ## AAAA-MM-GG — aprire — giro NN di /esplora
   - **Input:** sentimento, da evitare, vincoli, in una o due righe.
   - **Partenza:** immagini di partenza (giro e numero, o riferimento Figma) e, se usate, le query testuali.
   - **Immagini:** quante, quante per tipo di artefatto, gruppi.
   - **Portali:** raggiunti e usati; raggiunti senza immagini tenute; non raggiunti.
   - **Verifica a metà giro:** cosa ha detto Davide.
   - **Tenute e scarti:** se Davide li ha indicati, altrimenti "da indicare".
   ```
   Quando Davide indica le tenute di un giro già chiuso, registrale in `esplorazione.md` e aggiungi al diario una riga breve che le riporta, senza riscrivere la voce del giro.
9. **Riepilogo in chat**, breve: numero di immagini, quante per tipo di artefatto, gruppi, portali raggiunti e non raggiunti. Chiudi ricordando a Davide di usare `/clear` prima del giro successivo (lo storico resta in `esplorazione.md` e nel diario).
10. **Quando Davide dichiara un seme** (un titolo, un concetto, un'intenzione nati da un gruppo), registralo come direzione e rispondi da sparring per metterlo alla prova. Obiettivo dell'apertura: tre direzioni diverse tra loro.

Lotto: almeno 15 immagini per giro, dopo gli scarti di qualità e quelli didascalici; almeno metà artefatti di comunicazione e design, almeno due per tipo. Verifica con Davide dopo circa 10.
