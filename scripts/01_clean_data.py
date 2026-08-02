import pandas as pd

# ============================================
# STEP 1: Caricamento dato grezzo
# ============================================
df = pd.read_csv("../data/raw/videogames_sales_raw.csv")
print(f"Righe iniziali: {len(df)}")

# ============================================
# STEP 2: Pulizia colonne inutili
# ============================================
df = df.drop(columns=["img"])

# ============================================
# STEP 3: Pulizia e filtro date
# ============================================
# Convertiamo la data (formato gg-mm-aaaa) in tipo data vero
df["release_date"] = pd.to_datetime(df["release_date"], format="%d-%m-%Y", errors="coerce")
df["release_year"] = df["release_date"].dt.year.astype("Int64")

# Filtro range 2000-2024
df = df[(df["release_year"] >= 2000) & (df["release_year"] <= 2024)]
print(f"Righe dopo filtro anni 2000-2024: {len(df)}")

# Escludiamo "All" (dato aggregato multi-piattaforma, non una vera piattaforma)
df = df[df["console"] != "All"]
print(f"Righe dopo esclusione 'All': {len(df)}")

# ============================================
# STEP 4: Raggruppamento piattaforme in famiglie
# ============================================
platform_map = {
    "PS": "PlayStation", "PS2": "PlayStation", "PS3": "PlayStation",
    "PS4": "PlayStation", "PS5": "PlayStation", "PSP": "PlayStation",
    "PSV": "PlayStation", "PSN": "PlayStation",

    "XB": "Xbox", "X360": "Xbox", "XOne": "Xbox", "XS": "Xbox",
    "Series": "Xbox", "XBL": "Xbox",

    "GC": "Nintendo", "Wii": "Nintendo", "WiiU": "Nintendo", "NS": "Nintendo",
    "GBA": "Nintendo", "DS": "Nintendo", "DSi": "Nintendo", "DSiW": "Nintendo",
    "3DS": "Nintendo", "VC": "Nintendo", "WW": "Nintendo", "iQue": "Nintendo",
    "GB": "Nintendo", "GBC": "Nintendo", "N64": "Nintendo",
    "NES": "Nintendo", "SNES": "Nintendo",

    "PC": "PC", "OSX": "PC", "Linux": "PC",

    "Mob": "Mobile", "And": "Mobile", "iOS": "Mobile",
    "WinP": "Mobile", "Ouya": "Mobile", "GIZ": "Mobile",

    "DC": "Sega", "GG": "Sega", "SAT": "Sega", "GEN": "Sega",
    "SCD": "Sega", "S32X": "Sega",
}

# Tutto ciò che non è in mappa finisce in "Altro/Retro"
df["platform_family"] = df["console"].map(platform_map).fillna("Altro/Retro")

print("\nDistribuzione per famiglia piattaforma:")
print(df["platform_family"].value_counts())

# ============================================
# STEP 5: Creazione dei due dataset puliti
# ============================================

# Dataset A: analisi vendite (solo righe con total_sales presente)
df_sales = df[df["total_sales"].notna()].copy()
df_sales = df_sales[["title", "console", "platform_family", "genre", "publisher",
                      "developer", "release_year", "total_sales",
                      "na_sales", "jp_sales", "pal_sales", "other_sales"]]
print(f"\nDataset vendite: {len(df_sales)} righe")

# Dataset B: analisi qualità (solo righe con critic_score presente)
df_quality = df[df["critic_score"].notna()].copy()
df_quality = df_quality[["title", "console", "platform_family", "genre", "publisher",
                          "developer", "release_year", "critic_score"]]
print(f"Dataset qualità: {len(df_quality)} righe")

# ============================================
# STEP 6: Salvataggio
# ============================================
df_sales.to_csv("../data/processed/videogames_sales_clean.csv", index=False)
df_quality.to_csv("../data/processed/videogames_quality_clean.csv", index=False)
print("\nFile salvati in data/processed/")