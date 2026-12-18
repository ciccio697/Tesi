from GenDataset import create_dataset
from DataLoad import ( upload_dataset, clean_dataset, normalize_dataset )

fdir = './clienti.csv'
#df = create_dataset(fdir, 500)
df = upload_dataset(fdir)

# Pulizia e gestione dei valori mancanti
df = clean_dataset(df)

# Normalizzazione delle variabili numeriche
X_scaled, scaler = normalize_dataset(df)
 # Visualizzazione del risultato
print("\n--- DATASET PREPARATO ---")
print(df.head())

print("\n--- DATI NORMALIZZATI ---")
print(X_scaled.head())

print("\nPreparazione dei dati completata.")