---
description: Chiude la sessione — aggiorna STATO.md, fa commit e push
---

Chiudi la sessione:
1. Aggiorna `STATO.md` in modo puntuale. Struttura (max circa 40 righe; la storia va nel diario): Aggiornato (data); Fase corrente; Obiettivo della fase; Avanzamento; Documenti chiusi, pronti per il book; Decisioni vigenti di Davide; Aperto; Calendario; Prossimo passo.
   - Usa Edit sulle sole sezioni che cambiano; se una sezione manca, aggiungila con una Edit puntuale. Non riscrivere il file: niente Write, niente redirezioni o `sed -i` da terminale.
   - Aggiorna sempre la data in **Aggiornato**.
   - **Avanzamento** cambia con la fase. In apertura: giri fatti con l'ultima sezione Figma, direzioni emerse con il seme nelle parole di Davide, moodboard composte.
   - **Documenti chiusi**: elenco con dove si trovano (è la lista da cui il book prende i contenuti).
   - **Aperto**: riserve dello sparring e revisioni con pill ancora presenti; togli ciò che è risolto.
   - **Calendario**: fase in corso con la sua finestra, da `docs/piano.md`; prossima consegna delle 19:30 con cosa e di chi, se Davide lo indica (non inventarlo).
   - **Prossimo passo**: al massimo tre voci.
   - Non toccare la riga `**Fase corrente:**`. La fase la decide Davide: se pensi che vada cambiata, proponilo nel messaggio di chiusura e aspetta il suo ok.
   - Confronta la data di oggi con la finestra della fase in corso in `docs/piano.md`: se l'ha superata, segnalalo a Davide nel messaggio di chiusura.
2. **Diario.** Aggiungi in fondo a `log/diario.md` una voce breve (solo aggiunta, mai riscrittura: usa Edit sull'ultima riga o Bash con `>>`, non Write). Formato:
   ```
   ## AAAA-MM-GG — fase — richiesta in una riga
   - **Fatto:** cosa hai fatto, con quali strumenti o subagent.
   - **Decisioni di Davide:** …
   - **Correzioni di Davide:** cosa non andava e cosa voleva.
   - **Limiti:** dove hai dovuto inventare, cosa è stato bloccato, cosa non hai raggiunto.
   - **Candidati ratchet:** regole che secondo te mancano nell'harness, da proporre a Davide (non applicarle).
   ```
   I giri di `/esplora` hanno già la loro voce, scritta da `/esplora`: nella voce di sessione non ripeterli, rimanda alla voce del giro e riporta solo il resto (correzioni, decisioni, limiti).
   Se un campo è vuoto scrivi "nessuna". Per ricostruire gli strumenti usati puoi leggere `log/traccia.log`.
3. Fai commit e push su `main` (diario incluso) con un messaggio che riassume la sessione.
4. Ricorda a Davide di usare `/clear` prima del prossimo compito.
