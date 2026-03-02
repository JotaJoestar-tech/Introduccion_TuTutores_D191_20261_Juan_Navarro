# datos_prueba.py
import pandas as pd
from datetime import datetime

usuarios = pd.DataFrame([
    {"usuario": "est001", "password": "12345678", "rol": "estudiante", "nombre": "Juan Pérez", "email": "juan@correo.com", "matricula": "2026001"},
    {"usuario": "doc001", "password": "abcd1234", "rol": "docente", "nombre": "María Gómez", "email": "maria@correo.com", "departamento": "Matemáticas"},
    {"usuario": "admin", "password": "admin123", "rol": "administrador", "nombre": "Administrador", "email": "admin@correo.com"}
])

cursos = pd.DataFrame([
    {"codigo": "MAT101", "nombre": "Álgebra Básica", "docente": "doc001", "estudiantes": ["est001"], "creditos": 3}
])

calificaciones = {
    "est001": {"MAT101": "A"}
}

tutorias = pd.DataFrame([
    {"id": "TUT001", "docente": "doc001", "estudiante": "est001", "fecha": datetime(2026, 3, 5), "tema": "Repaso de Álgebra"}
])
