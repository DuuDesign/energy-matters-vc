---
description: Un giro di esplorazione per immagini nella fase di apertura
argument-hint: [sentimento, immagini di partenza, esclusioni, o indicazioni sul giro precedente]
---

Avvia un giro di esplorazione. Input di Davide: $ARGUMENTS

Scopo del giro: **arricchire le references di Davide**, cioè trovare immagini che reggano accanto alle sue. Le references sono il tetto. Una sola immagine all'altezza vale più di dieci sotto.

0. **Un giro per sessione.** All'inizio consiglia a Davide di lavorare con Opus e impegno alto (`/model opus`, `/effort high`): scegliere cosa tenere è giudizio, non raccolta. Alla fine gli ricordi `/clear` (passo 9).
1. **Raccogli l'input e distinguine le parti.** Leggi lo storico dei giri e la sezione "References — cosa conta" in `drive/apertura/esplorazione.md`. Nel brief di Davide separa:
   - **cosa far sentire** (il sentimento); se manca, chiedilo prima di partire;
   - **cosa evitare** (esclusioni e cose da non comunicare). Le esclusioni riguardano i **soggetti**, non il linguaggio di resa: se le references usano un linguaggio (es. il render digitale, i bagliori saturi), quel linguaggio resta nel campo anche quando un soggetto è escluso;
   - **le immagini di partenza**: prima di tutto il frame References di Davide in Figma; poi le immagini tenute nei giri precedenti, che vengono dopo e non lo sostituiscono mai; più l'eventuale immagine mentale.
   I **vincoli di senso** (es. "la persona al centro") orientano la scelta delle immagini, non diventano soggetti da cercare. Dal secondo giro, l'input comprende anche le indicazioni di Davide: cosa tiene, cosa scarta, dove spingere.
2. **Le chiavi le scrive Davide.**
   - **Con le references.** Guarda il frame References. Per ogni reference che non ha ancora una riga in "References — cosa conta", chiedi a Davide: *"Cosa conta, per te, in questa reference?"*. Bastano poche parole. Registra le risposte in quella sezione. Le chiavi del giro sono le sue righe, non una tua traduzione: non riassumerle in qualità generiche (trasparenza, gradiente, glow), perché descrivono migliaia di immagini mediocri e perdono ciò che rende forte la reference. Parti solo dopo le sue risposte.
   - **Senza references.** Se Davide dà solo parole, chiedigli prima: *"Hai un'immagine mentale, anche approssimativa?"*. Poi traduci sentimento e immagine in qualità visive e sensibili (luce, movimento, ritmo, materia, scala, relazione tra gli elementi), mostragliele in 3–5 righe e parti solo dopo il suo ok. Le chiavi non sono intenzioni: non dare loro nomi o titoli.
   - **Chiavi generate.** Se Davide lo chiede (es. "senza fotografie o reference"), mostra le chiavi come prove generate (HTML a risoluzione di prova in `prototipi/`, numerate per gruppo, senza nomi) invece che in parole. Queste prove *non* sono il risultato del giro: sono il passo 2. Davide sceglie quali tenere; poi traduci ogni prova tenuta in una riga di qualità e parti con la raccolta. Si cerca la qualità che la prova porta, mai immagini che le somiglino nella forma. Se non è chiaro se Davide vuole le prove come chiavi o come risultato, chiediglielo.
   - Le chiavi servono a **scegliere e scartare** le immagini, non a scrivere le query.
3. **Verifica la copertura prima di cercare.** Con Claude in Chrome apri i portali di priorità 1 (Pinterest, Are.na, Same Energy, Cosmos) e controlla di poterli usare: la pagina si carica, la ricerca risponde, le immagini si vedono. Se ne raggiungi meno di due, **fermati e avvisa Davide** prima di procedere: quali portali, cosa non funziona. Non ripiegare da solo su altre fonti.
4. **Esplora tu, con Claude in Chrome.** La ricerca la fa l'agente principale. Sui siti in cui il browser usa gli account di Davide: solo navigare e leggere (mai salvare pin, mettere like, seguire, commentare, creare o modificare bacheche).
   - **Si parte sempre dalle references.** Ogni giro riparte dal frame References, anche quando ci sono tenute dei giri precedenti: ripartire solo dal meglio del giro prima fa scendere ogni giro di un gradino.
   - **Segui gli autori delle references.** Per ogni reference cerca chi l'ha fatta (studio, designer, art director, progetto): apri la pagina del progetto, gli altri lavori dello stesso autore, gli studi e i progetti vicini (crediti, "altri progetti", pagine dello studio, Behance, siti di premi e di studi). È la via principale per restare al livello di esecuzione delle references. Vale solo per gli autori delle references e delle immagini tenute da Davide: non cercare nomi presi dalla tua memoria (Eliasson, Irwin…), che restituiscono il repertorio noto.
   - **Somiglianza visiva, di supporto.** Same Energy da un'immagine, ricerca visiva e "pin simili" di Pinterest, elementi correlati di Cosmos e Are.na. Questi motori raggruppano per colore e composizione, non per qualità: usali per allargare, non come fonte principale, e filtra ogni risultato con il confronto (sotto).
   - **La ricerca testuale è l'ultima risorsa**: per aprire un filone quando autori e affinità si esauriscono. Le query **non ricalcano la descrizione del brief né le chiavi**: usano parole di contesto, territorio o sentimento, non dell'oggetto descritto.
   - **Il confronto è il filtro.** Prima di tenere un'immagine, guardala accanto alle references: reggerebbe nel frame per livello di esecuzione, scala, contrasto e intensità? Se no, fuori, anche se corrisponde alle chiavi. Corrispondere a una chiave non basta.
   - **Archivi pubblici (priorità 3, facoltativo):** collezioni dei musei, Google Arts & Culture, Wikimedia Commons, archivi fotografici storici. Puoi delegarli al subagent `esploratore`, passandogli input, references e righe di Davide, immagini tenute, storico e i numeri da usare per le immagini.
   - **Test anti-didascalico:** scarta ogni immagine che illustra una parola del brief (es. gesto → mani, condurre → direttore d'orchestra, trasmettere → candela). Regola: se un'immagine si spiega con una parola del brief, è didascalica.
   - **Tipi di artefatto:** privilegia artefatti di comunicazione e design (grafica e poster, tipografia, interfacce e digitale, motion e interazione, identità). Non ci sono quote: il tipo non giustifica mai un'immagine sotto il livello delle references.
   - **Qualità:** scarta immagini sfocate, mosse senza intenzione o compresse. Sotto circa 600 px sul lato lungo cerca una versione migliore; se un'immagine è all'altezza delle references ma esiste solo in bassa risoluzione, tienila e segnalalo in `fonti.md`.
   - **Raccolta leggera:** dalle pagine estrai URL dell'immagine, titolo, fonte e autore (con `find`, `read_page` o il testo della pagina). Fai uno screenshot quando serve per valutare un'immagine o per il confronto con le references.
   - **Niente intenzioni:** per ogni immagine solo fonte, autore se noto e una riga sugli elementi visivi (forma, materia, luce, colore, gesto, composizione).
   - **Salva** le immagini in `drive/apertura/giro-NN/`, numerate, con `fonti.md` (fonte, autore, reference o immagine da cui è nata, tipo e una riga sugli elementi visivi). Se un'immagine non si può salvare, annota il link. Non cancellare file.
5. **Verifica a metà giro.** Dopo circa 5 immagini fermati: mettile nella sezione del giro in Figma (come al passo 6) e chiedi a Davide se **proseguire, correggere la rotta o fermarsi**. Riprendi solo dopo la sua risposta, seguendo le sue correzioni.
6. **Presenta a Davide in Figma.** Nella pagina Moodboard del file Figma del progetto crea una sezione "Giro NN" e disponi le immagini per gruppi di affinità: le immagini di uno stesso gruppo vicine tra loro, i gruppi distanziati. Ogni immagine è numerata e ha fonte e autore in didascalia. Distingui i gruppi solo con una lettera (A, B, C…), mai con un nome o un'intenzione. Metti le sezioni dei giri una accanto all'altra, in ordine. Non toccare il frame References né le aree in cui Davide compone le sue moodboard: questa sezione è il tavolo da cui lui prende. Usa le istruzioni del server Figma per le modifiche.
7. **Registra il giro** in `drive/apertura/esplorazione.md`: input (sentimento, da evitare, immagini di partenza, immagine mentale, vincoli), righe di Davide sulle references usate come chiavi, immagini con tipo e autore, gruppi, portali e autori seguiti, esito della verifica a metà giro, cosa Davide ha tenuto e scartato, sue indicazioni. Se Davide porta immagini nel frame References, registralo: è il segno che il giro ha arricchito il tetto.
8. **Diario.** Aggiungi in fondo a `log/diario.md` la voce del giro, senza aspettare `/chiudi` (solo aggiunta: Edit sull'ultima riga o Bash con `>>`, mai Write). Formato:
   ```
   ## AAAA-MM-GG — aprire — giro NN di /esplora
   - **Input:** sentimento, da evitare, vincoli, in una o due righe.
   - **Partenza:** references e immagini di partenza (giro e numero); autori seguiti; se usate, le query testuali.
   - **Immagini:** quante, di che tipo, gruppi.
   - **Portali:** raggiunti e usati; raggiunti senza immagini tenute; non raggiunti.
   - **Verifica a metà giro:** cosa ha detto Davide.
   - **Tenute e scarti:** se Davide li ha indicati, altrimenti "da indicare"; quante sono entrate nel frame References.
   ```
   Quando Davide indica le tenute di un giro già chiuso, registrale in `esplorazione.md` e aggiungi al diario una riga breve che le riporta, senza riscrivere la voce del giro.
9. **Riepilogo in chat**, breve: numero di immagini, tipi, gruppi, autori seguiti, portali raggiunti e non raggiunti. Chiudi ricordando a Davide di usare `/clear` prima del giro successivo (lo storico resta in `esplorazione.md` e nel diario).
10. **Quando Davide dichiara un seme** (un titolo, un concetto, un'intenzione nati da un gruppo), registralo come direzione e rispondi da sparring per metterlo alla prova. Obiettivo dell'apertura: tre direzioni diverse tra loro.

Lotto: circa 10 immagini per giro, solo quelle che reggono il confronto con le references; meno, se all'altezza ce ne sono meno. Nessuna quota di numero o di tipo. Verifica con Davide dopo circa 5.
