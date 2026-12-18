# ============================================================
# STRUTTURE E PARAMETRI DI CONFIGURAZIONE
# ============================================================
#
# cols: Definisce i campi che compongono il dataset.
#
# data_types: Definisce i tipi di dato associati alle colonne.
#
# profili: Definisce le tipologie di clienti e i relativi comportamenti
#          commerciali, con probabilità e intervalli di attività.
#
# settori: Elenca i possibili settori economici delle aziende clienti.
#
# dimensioni: Identifica le dimensioni delle aziende (Piccola, Media, Grande).
#
# dimensioni_fattore: Definisce i coefficienti economici applicati in base
#                     alla dimensione aziendale.
#
# zone: Elenca le aree geografiche di provenienza dei clienti.

# categorie: Definisce le tipologie di servizi informatici offerti
#            dalla società di consulenza.
#
# prezzi: Associa a ogni categoria di servizio un prezzo medio
#         ipotetico per richiesta.
#
# ============================================================
import pandas as pd
import numpy as np
from pathlib import Path

cols = [
    "id_cliente",
    "settore",
    "dimensione",
    "zona",
    "dt_iscrizione",
    "nricheste",
    "importo_tot",
    "ultima_richiesta",
    "cat_pref"
]

data_types = {
    "id_cliente": "int64",
    "settore": "string",
    "dimensione": "string",
    "zona": "string",
    "dt_iscrizione": "datetime64[ns]",
    "nricheste": "int64",
    "importo_tot": "float64",
    "ultima_richiesta": "int64",
    "cat_pref": "string"
}

prezzi = {
        "Consulenza": 1200,
        "Cloud": 1500,
        "Cybersecurity": 1800,
        "Data_Analytics": 1400,
        "Assistenza_IT": 600
    }

settori = [
    "Industria",
    "Commercio",
    "Servizi",
    "Finanza",
    "Retail",
    "Logistica"
]

dimensioni = [
    "Piccola",
    "Media",
    "Grande"
]

zone = [
    "Nord",
    "Centro",
    "Sud"
]

categorie = [
    "Consulenza",
    "Cloud",
    "Cybersecurity",
    "Data_Analytics",
    "Assistenza_IT"
]


profili = {
        "strategico": {
            "prob": 0.15,
            "richieste": (15, 40),
            "inattivita": (0, 30)
        },
        "abituale": {
            "prob": 0.25,
            "richieste": (8, 20),
            "inattivita": (5, 60)
        },
        "occasionale": {
            "prob": 0.30,
            "richieste": (2, 8),
            "inattivita": (20, 150)
        },
        "nuovo": {
            "prob": 0.15,
            "richieste": (1, 4),
            "inattivita": (0, 15)
        },
        "inattivo": {
            "prob": 0.15,
            "richieste": (2, 12),
            "inattivita": (90, 365)
        }
    }

dimensioni_fattore = {
        "Piccola": 0.5,
        "Media": 1.0,
        "Grande": 1.5
    }


def create_dataset(file, nrec):

    rng = np.random.default_rng(97)

    records = []


    for i in range(nrec):

        # Scelta comportamento commerciale
        profilo_nome = rng.choice(
            list(profili.keys()),
            p=[p["prob"] for p in profili.values()]
        )

        profilo = profili[profilo_nome]

        # Caratteristiche aziendali
        settore = rng.choice(settori)
        dimensione = rng.choice(dimensioni)
        zona = rng.choice(zone)
        categoria = rng.choice(categorie)

        # Data iscrizione: ultimi 3 anni
        giorni_iscrizione = int(rng.integers(30, 1096))

        dt_iscrizione = (
            pd.Timestamp.today().normalize()
            - pd.Timedelta(days=giorni_iscrizione)
        )

        # Numero di richieste
        min_req, max_req = profilo["richieste"]

        nricheste = int( rng.integers(min_req, max_req + 1) )

        # Giorni dall'ultima richiesta
        min_inatt, max_inatt = profilo["inattivita"]

        max_inatt = min(max_inatt, giorni_iscrizione)

        ultima_richiesta = int( rng.integers( min_inatt, max(min_inatt + 1, max_inatt + 1)))

        # Importo totale speso
        prezzo_base = prezzi[categoria]
        fattore_dimensione = dimensioni_fattore[dimensione]

        variabilita = rng.normal(1.0, 0.20)

        importo_tot = ( nricheste * prezzo_base * fattore_dimensione * max(0.5, variabilita)
        )

        records.append({
            "id_cliente": i + 1,
            "settore": settore,
            "dimensione": dimensione,
            "zona": zona,
            "dt_iscrizione": dt_iscrizione,
            "nricheste": nricheste,
            "importo_tot": round(importo_tot, 2),
            "ultima_richiesta": ultima_richiesta,
            "cat_pref": categoria
        })

    # Creazione DataFrame
    df = pd.DataFrame(records, columns=cols)

    # Conversione tipi
    df = df.astype({
        k: v for k, v in data_types.items()
        if k != "dt_iscrizione"
    })

    df["dt_iscrizione"] = pd.to_datetime(df["dt_iscrizione"])

  
    Path(file).parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(file, index=False, encoding="utf-8")
