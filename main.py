# main.py
import streamlit as st
import pandas as pd
from datos_prueba import usuarios, cursos, calificaciones, tutorias

st.title("Sistema TuTutores - Login")

usuario = st.text_input("Usuario")
password = st.text_input("Contraseña", type="password")

if st.button("Iniciar Sesión"):
    user_row = usuarios[usuarios['usuario'] == usuario]
    if not user_row.empty and user_row.iloc[0]['password'] == password:
        rol = user_row.iloc[0]['rol']
        st.success(f"¡Bienvenido {user_row.iloc[0]['nombre']}!")
        
        if rol == "docente":
            st.header("Vista Docente")
            st.subheader("Mis Cursos")
            st.table(cursos[cursos['docente'] == usuario])
            
            st.subheader("Tutorías Programadas")
            st.table(tutorias[tutorias['docente'] == usuario])
        
        elif rol == "estudiante":
            st.header("Vista Estudiante")
            st.subheader("Mis Cursos")
            mis_cursos = cursos[cursos['estudiantes'].apply(lambda est: usuario in est)]
            st.table(mis_cursos)
            
            st.subheader("Mis Calificaciones")
            st.write(calificaciones.get(usuario, {}))
            
            st.subheader("Mis Tutorías")
            st.table(tutorias[tutorias['estudiante'] == usuario])
        
        else:
            st.header("Vista Administrador")
            st.write("Funcionalidades de administración aquí...")
    else:
        st.error("Usuario o contraseña incorrectos")
