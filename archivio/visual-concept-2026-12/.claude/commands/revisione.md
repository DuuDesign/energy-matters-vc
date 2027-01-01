---
description: Lancia il revisore su un artefatto e posiziona le pill numerate dei problemi
argument-hint: [finale] [artefatto da rivedere]
---

Revisione richiesta da Davide: $ARGUMENTS

1. **Prepara l'artefatto.** Se è in Figma, individua il nodo. Se è HTML, producine prima uno screenshot.
2. **Delega al subagent `revisore`** passandogli: l'artefatto, il brief di artefatto, la fase corrente da `STATO.md`, `firma.md` se esiste, gli esempi di Davide se esistono. Non passargli la conversazione. Se l'argomento contiene "finale", fai lavorare il revisore con il modello Opus.
3. **Posiziona le pill**, una per problema, con lo stesso numero del resoconto (`REV 01`…):
   - **Figma:** sul punto del problema, tutte in un livello dedicato chiamato "Revisione" sopra l'artefatto, in un colore che non si confonde con il design. Usa le istruzioni del server Figma per le modifiche.
   - **HTML:** non toccare l'artefatto. Salva uno screenshot annotato con le pill in `revisioni/`.
4. **Presenta a Davide** il resoconto del revisore così com'è, senza ammorbidirlo.

**Le pill sono annotazioni temporanee: fanno eccezione al divieto di cancellare.**
- Elimina la singola pill quando il problema corrispondente è corretto.
- Elimina l'intero livello "Revisione" quando Davide dichiara chiusa la revisione.
- Gli screenshot annotati in `revisioni/` restano come traccia.
