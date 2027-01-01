# Modello di servizio
## Attori
- Produttori: fotovoltaico senza accumulo domestico, valorizzano automaticamente l'eccedenza.
- Consumatori: accedono a una disponibilità vantaggiosa senza dover acquistare fotovoltaico o accumulo.
- Prosumer: autoconsumano prioritariamente, mettono a disposizione il surplus e partecipano al consumo.
- Servizio: acquisizione, coordinamento, contabilità/tracciabilità, previsione e ripartizione, accessi e compatibilità.
- Rete elettrica, accumuli locali condivisi e soggetti abilitanti: ruoli e accordi effettivi da verificare. Non attribuire al servizio capacità tecniche o regolatorie non dimostrate.

## Flussi
```mermaid
flowchart LR
P[Produttori FV] -->|surplus automatico| R[Rete]
R --> C[Consumi contemporanei]
R --> A[Accumulo locale compensativo]
A --> D[Consumi differiti]
P -. dati .-> S[Servizio: attribuzione e valorizzazione]
S -. diritto di consumo .-> C
S -. diritto di consumo .-> D
S -. valore riconosciuto .-> P
O[Fornitura ordinaria] --> U[Utenti]
C --> U
D --> U
```

L'origine rinnovabile si riconosce attraverso un meccanismo virtuale/contabile; non si seguono i singoli elettroni. Il surplus è acquisito automaticamente, al netto dell'autoconsumo. Non c'è conferma giornaliera del produttore o del prosumer. È possibile riconoscere quantità acquisita al produttore e quantità inferiore erogabile al consumatore.

Quantitativamente weather-based; temporalmente on demand. Separazione temporale/logica fra produzione contabilizzata e diritto assegnato, con disponibilità giornaliera stabile una volta riconosciuta. La contemporaneità naturale di consumi e produzione riduce la necessità di stoccaggio; l'accumulo compensa lo sfasamento. Non serve presumere che tutto il surplus carichi e scarichi interamente una batteria. Come garantire la promessa senza sovradimensionamento resta da verificare.

Il servizio non è ancora un modello economico, regolatorio o ingegneristico validato. Dati di simulazione solo come esplorazione (vedi simulazione-torino.md).
