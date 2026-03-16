import streamlit as st
import usuarios_manager
import cursos_manager

st.title("Sistema De Tutores")

# --- Cargar estilos desde archivo externo ---
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# --- Inicializar datos desde CSV ---
if "usuarios" not in st.session_state:
    st.session_state.usuarios = usuarios_manager.cargar_usuarios()
if "cursos" not in st.session_state:
    st.session_state.cursos = cursos_manager.cargar_cursos()

usuarios = st.session_state.usuarios
cursos = st.session_state.cursos

# Variables de sesión
if "usuario" not in st.session_state:
    st.session_state.usuario = None
if "rol" not in st.session_state:
    st.session_state.rol = None
if "mostrar_registro" not in st.session_state:
    st.session_state.mostrar_registro = False

# --- LOGIN ---
if st.session_state.usuario is None:
    st.subheader("Iniciar Sesión")
    usuario = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Entrar"):
        user_row = usuarios[usuarios['usuario'] == usuario]
        if not user_row.empty and user_row.iloc[0]['password'] == password:
            st.session_state.usuario = usuario
            st.session_state.rol = user_row.iloc[0]['rol']
            st.success(f"¡Bienvenido {user_row.iloc[0]['nombre']}!")
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos")

    # --- BOTÓN PARA MOSTRAR FORMULARIO ---
    if not st.session_state.mostrar_registro:
        if st.button("Regístrate"):
            st.session_state.mostrar_registro = True
            st.rerun()

    # --- FORMULARIO DE REGISTRO ---
    if st.session_state.mostrar_registro:
        st.subheader("Registro de nuevo usuario")
        nuevo_usuario = st.text_input("Nuevo usuario")
        nueva_password = st.text_input("Nueva contraseña", type="password")
        nombre = st.text_input("Nombre completo")
        email = st.text_input("Email")
        rol = st.selectbox("Rol", ["estudiante", "docente", "administrador"])

        matricula = None
        departamento = None
        if rol == "estudiante":
            matricula = st.text_input("Matrícula")
        elif rol == "docente":
            departamento = st.text_input("Departamento")

        if st.button("Registrar"):
            if nuevo_usuario in usuarios['usuario'].values:
                st.error("Ese usuario ya existe")
            elif len(nueva_password) != 8:
                st.error("La contraseña debe tener exactamente 8 caracteres")
            else:
                nuevo_registro = {
                    "usuario": nuevo_usuario,
                    "password": nueva_password,
                    "rol": rol,
                    "nombre": nombre,
                    "email": email,
                    "matricula": matricula,
                    "departamento": departamento
                }
                usuarios.loc[len(usuarios)] = nuevo_registro
                usuarios_manager.guardar_usuarios(usuarios)
                st.success(f"Usuario {nombre} registrado correctamente como {rol}")
                st.session_state.mostrar_registro = False
                st.rerun()

# --- VISTAS SEGÚN ROL ---
else:
    usuario = st.session_state.usuario
    rol = st.session_state.rol

    if rol == "administrador":
        st.header("Vista Administrador")
        opcion = st.selectbox("Acción", ["Ver usuarios", "Ver cursos", "Crear curso", "Reportes"])

        if opcion == "Ver usuarios":
            st.dataframe(usuarios.style.set_properties(**{'text-align': 'center'}), use_container_width=True)

        elif opcion == "Ver cursos":
            st.dataframe(cursos.style.set_properties(**{'text-align': 'center'}), use_container_width=True)

        elif opcion == "Crear curso":
            st.subheader("Registrar nuevo curso")
            codigo = st.text_input("Código del curso")
            nombre = st.text_input("Nombre del curso")
            docente = st.selectbox("Docente asignado", usuarios[usuarios['rol']=="docente"]["usuario"].tolist())
            estudiantes = st.multiselect("Estudiantes inscritos", usuarios[usuarios['rol']=="estudiante"]["usuario"].tolist())
            creditos = st.number_input("Créditos", min_value=1, max_value=10, step=1)

            if st.button("Guardar curso"):
                if codigo in cursos['codigo'].values:
                    st.error("Ese código de curso ya existe")
                else:
                    nuevo_curso = {
                        "codigo": codigo,
                        "nombre": nombre,
                        "docente": docente,
                        "estudiantes": str(estudiantes),
                        "creditos": creditos
                    }
                    cursos.loc[len(cursos)] = nuevo_curso
                    cursos_manager.guardar_cursos(cursos)
                    st.success(f"Curso {nombre} registrado correctamente")
                    st.rerun()

        elif opcion == "Reportes":
            st.write(f"Total usuarios: {len(usuarios)}")
            st.write(f"Total cursos: {len(cursos)}")

        st.button("Cerrar Sesión", on_click=lambda: st.session_state.update({"usuario": None, "rol": None}))
