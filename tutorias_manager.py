import pandas as pd
import os

TUTORIAS_FILE = "tutorias.csv"

def cargar_tutorias():
    """Carga tutorías desde CSV o crea DataFrame vacío si no existe."""
    if os.path.exists(TUTORIAS_FILE):
        return pd.read_csv(TUTORIAS_FILE)
    else:
        return pd.DataFrame(columns=["id","docente","estudiante","fecha","tema"])

def guardar_tutorias(df):
    """Guarda tutorías en CSV."""
    df.to_csv(TUTORIAS_FILE, index=False)
