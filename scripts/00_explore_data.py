import pandas as pd

# Carica il dataset raw
df = pd.read_csv("../data/raw/videogames_sales_raw.csv")

# Panoramica generale: righe, colonne, tipi di dato
print(df.info())

# Quante righe hanno valori mancanti per colonna
print("\nValori mancanti per colonna:")
print(df.isnull().sum())

# Quante piattaforme diverse ci sono
print("\nPiattaforme uniche:")
print(df["console"].unique())
print(f"Totale piattaforme: {df['console'].nunique()}")

# Range temporale
print("\nRange date di uscita:")
print(df["release_date"].min(), "-", df["release_date"].max())