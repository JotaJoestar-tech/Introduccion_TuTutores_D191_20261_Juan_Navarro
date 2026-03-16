import streamlit as st
import pandas as pd
import db_manager
from db import init_db

# Inicializar Base de Datos en Supabase
init_db()

st.title("Sistema De Tutores")

# --- Cargar estilos desde archivo externo ---
try:
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# Variables de sesión
if "usuario_info" not in st.session_state:
    st.session_state.usuario_info = None
if "mostrar_registro" not in st.session_state:
    st.session_state.mostrar_registro = False

# --- LOGIN ---
if st.session_state.usuario_info is None:
    st.subheader("Iniciar Sesión")
    usuario = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Entrar"):
        user_data = db_manager.validar_login(usuario, password)
        if user_data:
            st.session_state.usuario_info = user_data
            st.success(f"¡Bienvenido {user_data['nombre']}!")
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos")

    # El registro de usuarios ha sido movido al panel de Administrador

# --- VISTAS SEGÚN ROL ---
else:
    usuario_actual = st.session_state.usuario_info
    rol = usuario_actual['rol']

    if rol == "administrador":
        st.header("Vista Administrador")
        opcion = st.selectbox("Acción", ["Gestión de Usuarios", "Gestión de Cursos", "Registrar Usuario", "Reportes"])

        if opcion == "Gestión de Usuarios":
            st.subheader("Usuarios Registrados")
            usuarios_data = db_manager.obtener_todos_usuarios()
            if usuarios_data:
                df = pd.DataFrame(usuarios_data)
                st.dataframe(df, use_container_width=True)
                
                st.divider()
                st.subheader("Editar / Eliminar Usuario (excepto administradores)")
                user_options = {f"{u['nombre']} ({u['usuario']})": u for u in usuarios_data}
                user_selected_key = st.selectbox("Seleccionar Usuario", [""] + list(user_options.keys()))
                
                if user_selected_key:
                    u_selected = user_options[user_selected_key]
                    if u_selected['rol'] == 'administrador':
                        st.warning("No se puede editar o eliminar explícitamente a otro administrador por seguridad.")
                    else:
                        with st.form("edit_user_form"):
                            st.write(f"Editando a: {u_selected['usuario']}")
                            new_nombre = st.text_input("Nombre", value=u_selected['nombre'])
                            new_email = st.text_input("Email", value=u_selected['email'])
                            new_matricula = st.text_input("Matrícula", value=u_selected.get('matricula') or "") if u_selected['rol'] == 'estudiante' else None
                            new_depto = st.text_input("Departamento", value=u_selected.get('departamento') or "") if u_selected['rol'] == 'docente' else None
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Actualizar"):
                                    if db_manager.actualizar_usuario(u_selected['id'], new_nombre, new_email, new_matricula, new_depto):
                                        st.success("Usuario actualizado correctamente.")
                                        st.rerun()
                                    else:
                                        st.error("Error al actualizar usuario.")
                            with col2:
                                if st.form_submit_button("Eliminar", type="primary"):
                                    if db_manager.eliminar_usuario(u_selected['id']):
                                        st.success("Usuario eliminado.")
                                        st.rerun()
                                    else:
                                        st.error("Error al eliminar usuario.")
            else:
                st.info("No hay usuarios registrados.")

        elif opcion == "Registrar Usuario":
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
                if db_manager.verificar_usuario_existe(nuevo_usuario):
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
                    if db_manager.registrar_usuario(nuevo_registro):
                        st.success(f"Usuario {nombre} registrado correctamente como {rol}")
                        st.rerun()
                    else:
                        st.error("Ocurrió un error al registrar en la base de datos.")

        elif opcion == "Gestión de Cursos":
            st.subheader("Cursos Registrados")
            cursos_data = db_manager.obtener_todos_cursos()
            if cursos_data:
                df = pd.DataFrame(cursos_data)
                st.dataframe(df, use_container_width=True)
                
                st.divider()
                st.subheader("Eliminar Curso")
                curso_options = {f"{c['nombre']} ({c['codigo']})": c['id'] for c in cursos_data}
                curso_selected_key = st.selectbox("Seleccionar Curso a Eliminar", [""] + list(curso_options.keys()))
                if curso_selected_key:
                    if st.button("Eliminar Curso Seleccionado"):
                        if db_manager.eliminar_curso(curso_options[curso_selected_key]):
                            st.success("Curso eliminado exitosamente.")
                            st.rerun()
                        else:
                            st.error("Error al eliminar curso.")
            else:
                st.info("No hay cursos registrados.")

            st.divider()
            st.subheader("Registrar nuevo curso")
            codigo = st.text_input("Código del curso")
            nombre = st.text_input("Nombre del curso")
            
            docentes = db_manager.obtener_usuarios_por_rol('docente')
            estudiantes = db_manager.obtener_usuarios_por_rol('estudiante')
            
            docente_opciones = {f"{d['nombre']} ({d['usuario']})": d['id'] for d in docentes}
            estudiante_opciones = {f"{e['nombre']} ({e['usuario']})": e['id'] for e in estudiantes}

            docente_seleccionado = st.selectbox("Docente asignado", list(docente_opciones.keys())) if docente_opciones else None
            estudiantes_seleccionados = st.multiselect("Estudiantes inscritos", list(estudiante_opciones.keys()))

            creditos = st.number_input("Créditos", min_value=1, max_value=10, step=1)

            if st.button("Guardar curso"):
                if db_manager.verificar_curso_existe(codigo):
                    st.error("Ese código de curso ya existe")
                elif not docente_seleccionado:
                    st.error("Debe seleccionar un docente")
                else:
                    curso_data = {
                        "codigo": codigo,
                        "nombre": nombre,
                        "docente_id": docente_opciones[docente_seleccionado],
                        "creditos": creditos
                    }
                    estudiantes_ids = [estudiante_opciones[e] for e in estudiantes_seleccionados]
                    
                    if db_manager.registrar_curso(curso_data, estudiantes_ids):
                        st.success(f"Curso {nombre} registrado correctamente")
                        st.rerun()
                    else:
                        st.error("Ocurrió un error al registrar el curso en la base de datos.")

        elif opcion == "Reportes":
            usuarios_data = db_manager.obtener_todos_usuarios()
            cursos_data = db_manager.obtener_todos_cursos()
            
            st.metric(label="Total Usuarios", value=len(usuarios_data))
            st.metric(label="Total Cursos", value=len(cursos_data))

    elif rol == "docente":
        st.header(f"Vista Docente: {usuario_actual['nombre']}")
        opcion = st.selectbox("Sección", ["Mis Cursos", "Mis Tutorías"])
        
        if opcion == "Mis Cursos":
            cursos_asignados = db_manager.obtener_cursos_por_docente(usuario_actual['id'])
            if cursos_asignados:
                st.subheader("Cursos Impartidos")
                df = pd.DataFrame(cursos_asignados)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No tienes cursos asignados actualmente.")

            st.subheader("Estudiantes Inscritos")
            estudiantes = db_manager.obtener_estudiantes_por_curso_docente(usuario_actual['id'])
            if estudiantes:
                df_est = pd.DataFrame(estudiantes)
                st.dataframe(df_est, use_container_width=True)
            else:
                st.info("No hay estudiantes inscritos en tus cursos.")

        elif opcion == "Mis Tutorías":
            tutorias = db_manager.obtener_tutorias_por_docente(usuario_actual['id'])
            if tutorias:
                st.subheader("Tutorías Programadas")
                df_tut = pd.DataFrame(tutorias)
                st.dataframe(df_tut, use_container_width=True)
            else:
                st.info("No tienes tutorías programadas.")
            
            st.divider()
            st.subheader("Programar Nueva Tutoría")
            estudiantes = db_manager.obtener_estudiantes_por_curso_docente(usuario_actual['id'])
            if estudiantes:
                est_opciones = {f"{e['nombre']} ({e['usuario']})": e['usuario'] for e in estudiantes}
                # Mapear usuario(str) a id(int)
                todos_usuarios = db_manager.obtener_todos_usuarios()
                user_to_id = {u['usuario']: u['id'] for u in todos_usuarios}

                est_seleccionado = st.selectbox("Seleccionar Estudiante", list(est_opciones.keys()))
                fecha = st.date_input("Fecha")
                tema = st.text_input("Tema a tratar")
                
                if st.button("Programar Tutoría"):
                    estudiante_id = user_to_id[est_opciones[est_seleccionado]]
                    if db_manager.registrar_tutoria(usuario_actual['id'], estudiante_id, fecha, tema):
                        st.success("Tutoría programada exitosamente.")
                        st.rerun()
                    else:
                        st.error("Error al programar tutoría.")
            else:
                st.warning("Necesitas tener estudiantes en tus cursos para programar tutorías.")


    elif rol == "estudiante":
        st.header(f"Vista Estudiante: {usuario_actual['nombre']}")
        opcion = st.selectbox("Sección", ["Mis Cursos", "Mis Tutorías"])

        if opcion == "Mis Cursos":
            cursos_inscritos = db_manager.obtener_cursos_por_estudiante(usuario_actual['id'])
            if cursos_inscritos:
                st.subheader("Cursos Inscritos")
                df = pd.DataFrame(cursos_inscritos)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No estás inscrito en ningún curso actualmente.")

        elif opcion == "Mis Tutorías":
            tutorias = db_manager.obtener_tutorias_por_estudiante(usuario_actual['id'])
            if tutorias:
                st.subheader("Mis Tutorías")
                df_tut = pd.DataFrame(tutorias)
                st.dataframe(df_tut, use_container_width=True)
            else:
                st.info("No tienes tutorías programadas.")
    
    st.button("Cerrar Sesión", on_click=lambda: st.session_state.update({"usuario_info": None}))

