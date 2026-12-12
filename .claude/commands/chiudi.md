---
description: Chiude la sessione — aggiorna STATO.md, fa commit e push
---

Chiudi la sessione:
1. Aggiorna `STATO.md` in modo puntuale: cosa è stato fatto, decisioni prese da Davide, riserve aperte dello sparring, prossimo passo.
   - Usa Edit sulle sole parti che cambiano; se una sezione manca, aggiungila con una Edit puntuale. Non riscrivere il file: niente Write, niente redirezioni o `sed -i` da terminale.
   - Non toccare la riga `**Fase corrente:**`. La fase la decide Davide: se pensi che vada cambiata, proponilo nel messaggio di chiusura e aspetta il suo ok.
2. **Diario.** Aggiungi in fondo a `log/diario.md` una voce breve (solo aggiunta, mai riscrittura: usa Edit sull'ultima riga o Bash con `>>`, non Write). Formato:
   ```
   ## AAAA-MM-GG — fase — richiesta in una riga
   - **Fatto:** cosa hai fatto, con quali strumenti o subagent.
   - **Decisioni di Davide:** …
   - **Correzioni di Davide:** cosa non andava e cosa voleva.
   - **Limiti:** dove hai dovuto inventare, cosa è stato bloccato, cosa non hai raggiunto.
   - **Candidati ratchet:** regole che secondo te mancano nell'harness, da proporre a Davide (non applicarle).
   ```
   Se un campo è vuoto scrivi "nessuna". Per ricostruire gli strumenti usati puoi leggere `log/traccia.log`.
3. Fai commit e push su `main` (diario incluso) con un messaggio che riassume la sessione.
4. Ricorda a Davide di usare `/clear` prima del prossimo compito.
