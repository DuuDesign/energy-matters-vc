---
description: Un giro di esplorazione per immagini nella fase di apertura
argument-hint: [sentimento, immagini di partenza, esclusioni, o indicazioni sul giro precedente]
---

Avvia un giro di esplorazione. Input di Davide: $ARGUMENTS

1. **Raccogli l'input.** Servono il sentimento (cosa deve far sentire) ed eventuali immagini di partenza ed esclusioni. Se manca il sentimento, chiedilo a Davide prima di partire. Dal secondo giro, l'input sono le sue indicazioni: cosa tiene, cosa scarta, dove spingere. Leggi lo storico dei giri in `drive/apertura/esplorazione.md`.
2. **Verifica la copertura prima di cercare.** Con Claude in Chrome apri i portali di priorità 1 (Pinterest, Are.na, Same Energy, Cosmos) e controlla di poterli usare: la pagina si carica, la ricerca risponde, le immagini si vedono. Se ne raggiungi meno di due, **fermati e avvisa Davide** prima di procedere: quali portali, cosa non funziona. Non ripiegare da solo su altre fonti.
3. **Esplora tu, con Claude in Chrome.** La ricerca la fa l'agente principale, partendo dai portali di priorità 1 e scendendo alla priorità 2 (Savee, Behance, It's Nice That, Fonts In Use) per allargare o quando la prima si esaurisce. Sui siti in cui il browser usa gli account di Davide: solo navigare e leggere (mai salvare pin, mettere like, seguire, commentare, creare o modificare bacheche).
   - **Archivi pubblici (priorità 3, facoltativo):** collezioni dei musei, Google Arts & Culture, Wikimedia Commons, archivi fotografici storici. Puoi delegarli al subagent `esploratore`, passandogli input, storico e i numeri da usare per le immagini.
   - **Varietà:** immagini lontane tra loro per tipo e per idea (foto, opere, grafica, oggetti, generativo…), non variazioni della stessa idea, salvo quando Davide chiede di spingere su un gruppo.
   - **Qualità:** scarta immagini sfocate, mosse senza intenzione, compresse o a bassa risoluzione (sotto circa 1000 px sul lato lungo). Se un riferimento è prezioso ma esiste solo in bassa qualità, cerca una versione migliore; se non c'è, lascialo fuori.
   - **Niente intenzioni:** per ogni immagine solo fonte e una riga sugli elementi visivi (forma, materia, luce, colore, gesto, composizione).
   - **Salva** le immagini in `drive/apertura/giro-NN/`, numerate, con `fonti.md` (fonte e una riga sugli elementi visivi). Se un'immagine non si può salvare, annota il link. Non cancellare file.
4. **Presenta a Davide in Figma.** Nella pagina Moodboard del file Figma del progetto crea una sezione "Giro NN" e disponi le immagini per gruppi di affinità: le immagini di uno stesso gruppo vicine tra loro, i gruppi distanziati. Ogni immagine è numerata e ha la fonte in didascalia. Distingui i gruppi solo con una lettera (A, B, C…), mai con un nome o un'intenzione. Metti le sezioni dei giri una accanto all'altra, in ordine. Non toccare le aree in cui Davide compone le sue moodboard: questa sezione è il tavolo da cui lui prende, non la moodboard. Usa le istruzioni del server Figma per le modifiche.
5. **Registra il giro** in `drive/apertura/esplorazione.md`: input, immagini, gruppi, portali, cosa Davide ha tenuto e scartato, sue indicazioni.
6. **Riepilogo in chat**, breve: numero di immagini, gruppi, portali raggiunti e non raggiunti. Chiudi ricordando a Davide di usare `/clear` prima del giro successivo (lo storico resta in `esplorazione.md`).
7. **Quando Davide dichiara un seme** (un titolo, un concetto, un'intenzione nati da un gruppo), registralo come direzione e rispondi da sparring per metterlo alla prova. Obiettivo dell'apertura: tre direzioni diverse tra loro.

Lotto: almeno 15 immagini per giro, dopo gli scarti di qualità.
