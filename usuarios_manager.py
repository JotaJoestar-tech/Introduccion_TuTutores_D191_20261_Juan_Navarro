import pandas as pd
import os

USUARIOS_FILE = "usuarios.csv"

def cargar_usuarios():
    """Carga usuarios desde CSV o crea DataFrame vacío si no existe."""
    if os.path.exists(USUARIOS_FILE):
        return pd.read_csv(USUARIOS_FILE)
    else:
        return pd.DataFrame(columns=["usuario","password","rol","nombre","email","matricula","departamento"])

def guardar_usuarios(df):
    """Guarda usuarios en CSV."""
    df.to_csv(USUARIOS_FILE, index=False)
