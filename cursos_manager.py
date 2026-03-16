import pandas as pd
import os

CURSOS_FILE = "cursos.csv"

def cargar_cursos():
    """Carga cursos desde CSV o crea DataFrame vacío si no existe."""
    if os.path.exists(CURSOS_FILE):
        return pd.read_csv(CURSOS_FILE)
    else:
        return pd.DataFrame(columns=["codigo","nombre","docente","estudiantes","creditos"])

def guardar_cursos(df):
    """Guarda cursos en CSV."""
    df.to_csv(CURSOS_FILE, index=False)
