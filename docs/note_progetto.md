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
