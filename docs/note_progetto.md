# Note di progetto — Capstone Videogames

## Setup Git (data: 26/07/2026)
Creato .gitignore per escludere ambiente virtuale (venv/) e file cache Python.
Dataset (raw + processed) tenuti versionati nel repo (7.9 MB, ben sotto il
limite GitHub di 100MB) per rendere il progetto immediatamente riproducibile
da chi lo clona, senza dover riscaricare da Kaggle.

## Step 1 — Scelta del dataset (data: 26/07/2026)
Dataset scelto: "Video Game Sales with Ratings" (Kaggle, autore sidtwr)
URL: https://www.kaggle.com/datasets/sidtwr/videogames-sales-dataset

Motivazione:
- Contiene sia dati di vendita (globali e per regione) sia rating (critica e utenti)
- Copre piattaforma, genere, publisher, sviluppatore, anno, ESRB rating
- Necessario per rispondere alla domanda di ricerca: confronto tra piattaforme
  su vendite, prezzo/rating, generi dominanti

Limiti noti:
- Dati non completi per tutte le righe (mancano rating Metacritic per alcune piattaforme)
- Righe con dati completi: ~6.900 su totale dataset
- Verrà gestito con pulizia dati in Python (step successivo)

Alternativa scartata: dataset "videogamesales" (gregorut) — solo vendite, no rating.

## Aggiornamento scelta dataset (data: 26/07/2026)
Dataset sostituito con: "Video Game Sales & Industry Data (1980-2024)" (Kaggle, autore bhushandivekar)
URL: https://www.kaggle.com/datasets/bhushandivekar/video-game-sales-and-industry-data-1980-2024

Motivazione sostituzione:
- Il dataset precedente si fermava al 2018-2020
- Questo copre fino a inizio 2024, con oltre 64.000 giochi (dataset più ampio)
- Include comunque vendite globali/regionali, generi, piattaforme, publisher, valutazioni critica

Nota metodologica: i dati di vendita dei videogiochi non sono pubblicati ufficialmente
in tempo reale da nessuna azienda; ogni dataset è quindi una stima aggregata da fonti terze
con un limite temporale intrinseco. L'analisi si concentra su trend strutturali
(piattaforma/genere/rating) più che su una fotografia "ad oggi".

## Step 2 — Verifica raw vs cleaned (data: 26/07/2026)
Ottenuti due file dallo zip Kaggle: una versione raw (64.017 righe) e una
già "cleaned" fornita dall'autore (18.833 righe).

Decisione: usare la versione RAW e pulirla autonomamente in Python.

Motivazione:
- La versione cleaned elimina le vendite regionali (NA/JP/PAL/other) e la data
  di uscita esatta, riducendo le possibilità di analisi
- Probabile pulizia semplicistica (dropna) da parte dell'autore originale
- Pulire i dati autonomamente dimostra la competenza richiesta dal capstone

File raw salvato in: data/raw/videogames_sales_raw.csv
Colonne: img, title, console, genre, publisher, developer, critic_score,
total_sales, na_sales, jp_sales, pal_sales, other_sales, release_date, last_update
Nota: colonna "img" (link boxart) verrà scartata in fase di pulizia, non utile all'analisi

## Step 3 — Esplorazione dataset raw (data: 26/07/2026)
Eseguito script 00_explore_data.py su videogames_sales_raw.csv (64.016 righe, 14 colonne).

Risultati chiave:
- critic_score: solo 6.678 righe compilate (~10%)
- total_sales: solo 18.922 righe compilate (~30%)
- console: 81 piattaforme uniche, troppo granulari (includono sistemi di nicchia/storici)
- release_date: range 1977-2024

Decisioni prese:
1. RANGE TEMPORALE: filtrare il dataset dal 2000 al 2024 (24 anni, mercato moderno
   e periodo personalmente rilevante per l'autore del progetto)
2. STRATEGIA DATI MANCANTI: creare due dataset puliti separati dalla stessa fonte,
   invece di uno solo con dropna aggressivo:
   - dataset "sales": righe con total_sales non nullo → analisi vendite per piattaforma/genere
   - dataset "quality": righe con critic_score non nullo → analisi rating per piattaforma/genere
   (i due dataset verranno comunque incrociati dove i dati coesistono)
3. PIATTAFORME: da raggruppare in famiglie (PlayStation, Xbox, Nintendo, PC, altro/retro)
   nello script di pulizia, per rendere il confronto leggibile
4. Colonna "img" (link boxart): scartata, non utile all'analisi

## Step 4 — Script di pulizia dati (data: 26/07/2026)
Creato scripts/01_clean_data.py. Pipeline:
1. Caricamento raw (64.016 righe)
2. Rimozione colonna "img" (non utile all'analisi)
3. Parsing release_date, filtro anni 2000-2024 → 44.594 righe
4. Esclusione valore "console" = "All" (dato aggregato, non piattaforma reale) → 43.711 righe
5. Mappatura console → platform_family (PlayStation, Xbox, Nintendo, PC, Mobile, Sega, Altro/Retro)
6. Split in due dataset puliti:
   - videogames_sales_clean.csv (17.165 righe, richiede total_sales presente)
   - videogames_quality_clean.csv (6.142 righe, richiede critic_score presente)

Distribuzione finale per famiglia:
PlayStation 13.191 | Nintendo 12.674 | PC 9.500 | Xbox 6.274 |
Mobile 1.195 | Sega 533 | Altro/Retro 344

Correzione applicata durante il testing: GB/GBC/N64/NES/SNES erano stati
dimenticati nella mappatura Nintendo iniziale; corretto dopo controllo
del contenuto di "Altro/Retro". Escluso anche il valore "All" (883 righe),
che rappresentava dati aggregati multi-piattaforma non utilizzabili nel confronto.

File salvati in: data/processed/

## Step 5 — Import e modellazione in Power BI (data: 02/08/2026)
Importati i due CSV puliti (videogames_sales_clean, videogames_quality_clean).
Controllati e corretti i tipi di dato (release_year → intero, colonne sales
e critic_score → decimale).

Creata relazione tra le tabelle tramite chiave composita:
chiave_univoca = title + console + release_year (concatenati con "|")
Motivazione: nessuna colonna singola era sufficientemente univoca (es. stesso
titolo su più piattaforme), serviva una combinazione di campi.
Relazione impostata come molti-a-molti.

## Correzione — Bug formato release_year (data: 02/08/2026)
In Power BI, release_year mostrava valori errati (es. 2013 → 20130) a causa
di ".0" residuo nel CSV (pandas aveva salvato release_year come float per
via di alcune date NaT). Corretto in Python usando .astype("Int64") invece
di .dt.year semplice, che gestisce interi con valori mancanti senza aggiungere ".0".
Rigenerati i CSV e aggiornato il dataset in Power BI.

## Osservazione — Copertura temporale dataset vendite (data: 02/08/2026)
Il dataset videogames_sales_clean, pur filtrato per il range 2000-2024, mostra
in pratica un anno massimo effettivo di ~2020, non 2024.
Motivazione: total_sales è un dato che si consolida nel tempo; i titoli 2021-2024
sono troppo recenti per avere cifre di vendita stabili, quindi molte righe hanno
total_sales mancante e vengono escluse dal dataset vendite (non dal dataset qualità).
Conseguenza: la dashboard "vendite" va letta come rappresentativa del periodo
2000-~2020, mentre la dashboard "qualità/rating" copre più correttamente fino al 2024.

## Step 6 — Costruzione Pagina 1 "Overview" (data: 02/08/2026)
Creata prima pagina della dashboard con:
- 4 card KPI: Vendite Totali (Somma), Numero di Giochi (Conteggio distinto),
  Numero di Piattaforme (Conteggio distinto), range anni Dal/Al (misure DAX
  Anno Min / Anno Max con FORMAT() per evitare l'arrotondamento automatico
  in "K" delle Unità di visualizzazione delle card)
- Grafico a barre: Vendite Totali per Piattaforma (con platform_family anche
  in Legenda, per colorare ogni barra secondo il tema)
- Grafico a linee: Trend Vendite 2000-2024
- Slicer: Genere (dropdown) e Anno di Rilascio (slider "Tra", stile range)

Bug risolto durante la costruzione: release_year mostrava "20K" invece di
"2000"/"2024" nelle card Dal/Al a causa delle Unità di visualizzazione non
disponibili/non trovate nel pannello Formato — risolto sostituendo il campo
diretto con misure DAX basate su FORMAT(), che restituendo testo puro
bypassano il problema.

## Step 7 — Costruzione Pagina 2 "Generi per Piattaforma" (data: 04/08/2026)
Creata seconda pagina con:
- Matrice: Generi (righe) x Famiglia piattaforma (colonne) x Totale vendite
  (valori), con formattazione condizionale attiva (colore sfondo a sfumatura,
  minimo = colore sfondo tema #1A1A2E, massimo = ciano neon #00D9FF) per
  renderla una vera heatmap leggibile
- Grafico a barre in pila 100%: Composizione % Generi per Piattaforma
- Slicer: Anno di rilascio (range)
- Due misure DAX aggiunte per riempire lo spazio libero vicino allo slicer:
  - Genere Top: genere con vendite totali più alte (TOPN su ALL(genre))
  - Piattaforma Top: piattaforma leader per vendite (TOPN su ALL(platform_family))
  mostrate in due card ("Genere più venduto" / "Piattaforma Leader")

Risultato: Sports risulta il genere più venduto, PlayStation la piattaforma leader.

## Step 8 — Costruzione Pagina 3 "Qualità e Rating" (data: 04/08/2026)
Creata terza pagina, basata principalmente su videogames_quality_clean:
- Grafico a barre: Rating Medio per Piattaforma (aggregazione critic_score = Media,
  mai Somma, trattandosi di un punteggio e non di una quantità additiva)
- Grafico a dispersione: Rating della Critica (asse X) vs Vendite Totali (asse Y),
  con Dettagli = title (non solo platform_family, altrimenti Power BI aggrega
  tutto in 7 punti-media invece di mostrare la vera dispersione per singolo gioco),
  Legenda = platform_family
- Slicer: Genere e Piattaforma (dropdown)
- Card: Rating Medio generale (72,02)

Osservazione dal grafico a dispersione: la maggior parte dei titoli si concentra
su vendite contenute indipendentemente dal rating, ma i picchi di vendita più
alti (800K+) si registrano quasi solo tra i giochi con rating alto (70+) — un
rating alto sembra necessario ma non sufficiente per il successo commerciale.

DA COMPLETARE su questa pagina:
- Aggiungere linea di tendenza sullo scatter plot (Formato > Linea di tendenza)
- Ridimensionare scatter e colonna destra per eliminare spazio vuoto in alto

## Step 9 — Tema grafico personalizzato (data: 05/08/2026)
Creato e importato tema JSON custom "Dark Gaming Neon": sfondo blu scuro
(#1A1A2E), 7 colori neon per le famiglie piattaforma (ciano, verde, magenta,
ambra, viola, arancio, grigio), testo chiaro (#F0F0F5). Applicato a tutte
le pagine tramite Visualizza > Temi > Sfoglia temi.
File salvato anche in powerbi/tema_dark_gaming.json, versionato nel repo.

## Step 10 — Rifinitura estetica pagine (data: 05/08/2026)
Interventi di pulizia layout su tutte le pagine:
- Rimossa legenda ridondante dai grafici a barre dove le categorie erano
  già leggibili dall'asse (Pagina 1, Pagina 3)
- Etichette dati attivate dove necessario per leggibilità
- Slicer standardizzati in formato dropdown per coerenza tra le pagine
- Formattazione condizionale (heatmap) attivata sulla matrice di Pagina 2
- Decimali superflui (",00") rimossi dai valori della matrice
- Ridimensionamento elementi per eliminare spazi vuoti nel canvas (Pagina 1
  e Pagina 2 completate; Pagina 3 ancora da sistemare, vedi Step 8)

## Step 11 — README.md (data: 05/08/2026)
Creato README.md completo in root del progetto: presentazione, obiettivo,
tecnologie, fonte dati con nota metodologica, struttura repository, pipeline
ETL riassunta, struttura dashboard per pagina, principali insight.

## Step 12 — Costruzione Pagina 4 "Multi-piattaforma vs Esclusive" (data: 06/08/2026)
Creata quarta pagina su videogames_sales_clean. Due nuove colonne calcolate DAX:

- Numero Piattaforme = CALCULATE(DISTINCTCOUNT(console), ALLEXCEPT(tabella, title))
  Conta quante piattaforme diverse ha lo stesso titolo, ignorando ogni altro filtro
  di riga tranne il titolo stesso (ALLEXCEPT). Verificato che il dato fosse corretto
  filtrando un titolo noto ("007: Quantum of Solace") su una tabella temporanea:
  inizialmente sembrava dare "36" invece di "6" piattaforme, ma era solo un artefatto
  di aggregazione (Somma applicata a un valore già ripetuto identico su ogni riga
  dello stesso titolo, anziché Primo valore/Massimo) — i dati sorgente erano corretti,
  nessuna pulizia aggiuntiva necessaria in Python.

- Tipo Uscita = IF(Numero Piattaforme = 1, "Esclusiva", "Multi-piattaforma")

Visualizzazioni create:
- Grafico a barre raggruppate: Numero Titoli per Tipo di Uscita e Piattaforma
  (Asse = Tipo Uscita, Legenda = platform_family, Valori = title conteggio distinto)
- Grafico a barre: Vendite Medie per Tipo di Uscita (total_sales aggregato a Media,
  non Somma, per confrontare la vendita media di ogni singola pubblicazione)
- Due card: Titoli Esclusivi (8.327) e Titoli Multi-piattaforma (3.092), filtrate
  sul campo Tipo Uscita
- Slicer: Genere (dropdown)

Risultati principali:
- Le uscite multi-piattaforma vendono in media oltre il doppio rispetto alle
  esclusive (~43 vs ~18). Nota interpretativa aggiunta al README: possibile bias
  di selezione (i publisher tendono a rendere multi-piattaforma i titoli già
  considerati più promettenti), non necessariamente rapporto causa-effetto diretto
- Le esclusive sono comunque la maggioranza dei titoli (8.327 vs 3.092)
- Tra le esclusive domina Nintendo, tra le multi-piattaforma domina PlayStation;
  Xbox ha pochissime esclusive ma un buon numero di titoli multi-piattaforma,
  coerente con la strategia Microsoft recente orientata al cross-platform

DA COMPLETARE su questa pagina:
- Slicer Genere ancora da convertire in stile dropdown per coerenza con le altre pagine
- Etichette dati da attivare sul grafico a barre raggruppate
- Reinserire/riposizionare il grafico "Vendite Medie per Tipo di Uscita" sulla pagina

## Step 13 — Aggiornamento README.md (data: 10/08/2026)
Aggiornato README con: domanda di ricerca sulla Pagina 4, tema visivo custom
citato in tecnologie/struttura/dashboard, descrizione Pagina 4, insight aggiornati
con i risultati multi-piattaforma vs esclusive (inclusa nota su correlazione/causalità).

Ancora da fare prima della consegna finale:
- Completare i ritocchi rimasti in sospeso su Pagina 3 (linea di tendenza, resize)
  e Pagina 4 (dropdown genere, etichette dati, grafico vendite medie da reinserire)
- Giro finale di coerenza estetica su tutte e 4 le pagine insieme
- Aggiungere screenshot delle pagine finali al README