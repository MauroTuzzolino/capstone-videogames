# 🎮 Videogame Market Analysis — Capstone Project

Analisi del mercato videoludico (2000–2024) con confronto tra piattaforme (PlayStation, Xbox, Nintendo, PC, Mobile, Sega), realizzata come capstone project del percorso Data Analyst — Epicode.

## Presentazione del progetto

Il progetto analizza oltre 40.000 titoli videoludici per confrontare le performance commerciali e qualitative tra le diverse piattaforme di gioco. L'obiettivo è unire un interesse personale per il mondo videoludico a un'analisi dati concreta in ottica business intelligence, producendo una dashboard interattiva pronta per il portfolio.

## Obiettivo

Rispondere a queste domande di ricerca:
- Quali generi dominano su ciascuna piattaforma?
- Come variano vendite e rating tra le diverse famiglie di piattaforme?
- Esiste una correlazione tra rating della critica e successo commerciale?
- Le uscite multi-piattaforma performano meglio delle esclusive?
- Come è cambiato il mercato videoludico nel periodo 2000–2024?

## Tecnologie utilizzate

- **Python** (pandas) — estrazione, pulizia e trasformazione dei dati grezzi (ETL)
- **Power BI** — data modeling, misure e colonne calcolate DAX, dashboard interattiva, tema visivo personalizzato
- **Git/GitHub** — versionamento del progetto

## Fonte dati

Dataset "Video Game Sales & Industry Data (1980–2024)" (Kaggle, autore bhushandivekar), oltre 64.000 titoli con vendite globali/regionali, rating della critica, generi, piattaforme e publisher.

**Nota metodologica:** i dati di vendita dei videogiochi non sono pubblicati ufficialmente in tempo reale da nessuna azienda; ogni dataset è quindi una stima aggregata da fonti terze. Il dataset vendite, pur filtrato 2000–2024, copre effettivamente fino al 2020 (le vendite si consolidano nel tempo); il dataset qualità/rating copre correttamente fino al 2024.

## Struttura del repository

```
capstone-videogames/
├── data/
│   ├── raw/              → dataset originale, non modificato
│   └── processed/        → dataset puliti, pronti per Power BI
├── scripts/
│   ├── 00_explore_data.py    → esplorazione iniziale del dataset
│   └── 01_clean_data.py      → pipeline di pulizia ed export
├── powerbi/
│   ├── capstone_videogames.pbix
│   └── tema_dark_gaming.json → tema visivo personalizzato della dashboard
├── docs/
│   └── note_progetto.md      → log delle decisioni prese durante il progetto
└── README.md
```

## Pipeline di pulizia dati (ETL)

1. Caricamento dataset raw (64.016 righe)
2. Rimozione colonne non utili all'analisi
3. Filtro sul periodo 2000–2024
4. Raggruppamento delle console in famiglie di piattaforma (PlayStation, Xbox, Nintendo, PC, Mobile, Sega, Altro/Retro)
5. Split in due dataset puliti:
   - `videogames_sales_clean.csv` — analisi vendite (righe con vendite disponibili)
   - `videogames_quality_clean.csv` — analisi rating (righe con punteggio critica disponibile)

## Dashboard — struttura

**Pagina 1 — Overview**: KPI generali, distribuzione vendite per piattaforma, trend storico 2000–2020.

**Pagina 2 — Generi per piattaforma**: matrice heatmap genere × piattaforma, composizione percentuale dei generi per ciascuna piattaforma.

**Pagina 3 — Qualità e Rating**: rating medio per piattaforma, correlazione tra rating della critica e vendite totali.

**Pagina 4 — Multi-piattaforma vs Esclusive**: confronto tra titoli pubblicati su una sola piattaforma (esclusive) e titoli pubblicati su più piattaforme, sia in termini di numero di titoli per piattaforma sia di vendite medie.

La dashboard utilizza un tema visivo dark/neon personalizzato, creato appositamente per il progetto (`tema_dark_gaming.json`).

## Principali insight

- PlayStation è la piattaforma leader per vendite complessive nel periodo analizzato
- Il genere Action domina su quasi tutte le piattaforme, con PlayStation come principale traino; il genere Sports risulta invece il più venduto in assoluto
- Un rating alto sembra necessario (ma non sufficiente) per raggiungere le vendite più alte: la maggior parte dei titoli si concentra su vendite contenute a prescindere dal rating, ma i picchi di vendita più alti si registrano quasi esclusivamente tra i giochi meglio recensiti
- Le uscite multi-piattaforma vendono, in media, oltre il doppio rispetto alle esclusive — un dato che va però letto con cautela: è probabile che i publisher scelgano di pubblicare su più piattaforme proprio i titoli già considerati più promettenti (grandi franchise, budget elevati), più che essere la strategia multi-piattaforma di per sé a causare le vendite più alte
- Le esclusive restano comunque la maggioranza dei titoli pubblicati (8.327 contro 3.092 multi-piattaforma), con Nintendo leader tra le esclusive e PlayStation leader tra le uscite multi-piattaforma; Xbox si distingue per una presenza quasi trascurabile tra le esclusive ma significativa tra le multi-piattaforma, coerente con la strategia recente di Microsoft orientata alla disponibilità cross-platform

## Autore

Progetto realizzato come capstone finale del percorso Data Analyst presso Epicode (2026).