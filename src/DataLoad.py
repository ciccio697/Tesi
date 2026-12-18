import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler

def upload_dataset(file):
    file = Path(file)
    if not file.exists():
        raise FileNotFoundError(f"File non trovato: {file}")
    df = pd.read_csv(file)
    return df

def clean_dataset(df):
    df = df.drop_duplicates(subset="id_cliente")
    numeric_cols = ["nricheste", "importo_tot", "ultima_richiesta"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].median())
    return df

def normalize_dataset(df):
    num_cols = ["nricheste", "importo_tot", "ultima_richiesta"]
    X = df[num_cols].copy()
    scaler = StandardScaler()
    X_scaled = pd.DataFrame(
        scaler.fit_transform(X),
        columns=num_cols,
        index=df.index   )

    return X_scaled, scaler