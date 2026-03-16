from db import get_db_connection
from psycopg2.extras import RealDictCursor

# --- USUARIOS ---

def validar_login(usuario, password):
    """Valida las credenciales y retorna el usuario si son correctas, None si no."""
    conn = get_db_connection()
    if not conn: return None
    
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM usuarios WHERE usuario = %s AND password = %s", (usuario, password))
            return cur.fetchone()
    finally:
        conn.close()

def verificar_usuario_existe(usuario):
    """Verifica si un nombre de usuario ya existe."""
    conn = get_db_connection()
    if not conn: return False
    
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM usuarios WHERE usuario = %s", (usuario,))
            return cur.fetchone() is not None
    finally:
        conn.close()

def registrar_usuario(usuario_data):
    """Registra un nuevo usuario en la base de datos."""
    conn = get_db_connection()
    if not conn: return False
    
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO usuarios (usuario, password, rol, nombre, email, matricula, departamento)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                usuario_data['usuario'],
                usuario_data['password'],
                usuario_data['rol'],
                usuario_data['nombre'],
                usuario_data['email'],
                usuario_data.get('matricula'),
                usuario_data.get('departamento')
            ))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error registrando usuario: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def obtener_todos_usuarios():
    """Obtiene todos los usuarios (para vista administrador)."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, usuario, rol, nombre, email, matricula, departamento FROM usuarios")
            return cur.fetchall()
    finally:
        conn.close()

def obtener_usuarios_por_rol(rol):
    """Obtiene usuarios de un rol especifico."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, usuario, nombre FROM usuarios WHERE rol = %s", (rol,))
            return cur.fetchall()
    finally:
        conn.close()

def actualizar_usuario(usuario_id, nombre, email, matricula=None, departamento=None):
    """Actualiza datos de un usuario."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE usuarios 
                SET nombre = %s, email = %s, matricula = %s, departamento = %s 
                WHERE id = %s
            """, (nombre, email, matricula, departamento, usuario_id))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error actualizando usuario: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def eliminar_usuario(usuario_id):
    """Elimina un usuario por su ID."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM usuarios WHERE id = %s", (usuario_id,))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error eliminando usuario: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

# --- CURSOS ---

def verificar_curso_existe(codigo):
    """Verifica si un codigo de curso ya existe."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM cursos WHERE codigo = %s", (codigo,))
            return cur.fetchone() is not None
    finally:
        conn.close()

def registrar_curso(curso_data, estudiantes_ids):
    """Registra un nuevo curso y sus estudiantes."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            # Insertar curso
            cur.execute("""
                INSERT INTO cursos (codigo, nombre, docente, creditos)
                VALUES (%s, %s, %s, %s) RETURNING id
            """, (
                curso_data['codigo'],
                curso_data['nombre'],
                curso_data['docente_id'],
                curso_data['creditos']
            ))
            curso_id = cur.fetchone()[0]
            
            # Insertar estudiantes inscritos
            for est_id in estudiantes_ids:
                cur.execute("""
                    INSERT INTO curso_estudiantes (curso_id, estudiante_id)
                    VALUES (%s, %s)
                """, (curso_id, est_id))
                
            conn.commit()
            return True
    except Exception as e:
        print(f"Error registrando curso: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def obtener_todos_cursos():
    """Obtiene todos los cursos con el nombre del docente."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT c.id, c.codigo, c.nombre, c.creditos, u.nombre as docente_nombre
                FROM cursos c
                LEFT JOIN usuarios u ON c.docente = u.id
            """)
            return cur.fetchall()
    finally:
        conn.close()

def obtener_cursos_por_docente(docente_id):
    """Obtiene los cursos asignados a un docente y la cantidad de inscritos."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT c.codigo, c.nombre, c.creditos, count(ce.estudiante_id) as num_estudiantes
                FROM cursos c
                LEFT JOIN curso_estudiantes ce ON c.id = ce.curso_id
                WHERE c.docente = %s
                GROUP BY c.id
            """, (docente_id,))
            return cur.fetchall()
    finally:
        conn.close()

def obtener_estudiantes_por_curso_docente(docente_id):
    """Obtiene los estudiantes asignados a los cursos de un docente."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT DISTINCT u.usuario, u.nombre, u.email, u.matricula
                FROM usuarios u
                JOIN curso_estudiantes ce ON u.id = ce.estudiante_id
                JOIN cursos c ON ce.curso_id = c.id
                WHERE c.docente = %s
                ORDER BY u.nombre
            """, (docente_id,))
            return cur.fetchall()
    finally:
        conn.close()

def obtener_cursos_por_estudiante(estudiante_id):
    """Obtiene los cursos en los que un estudiante está inscrito."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT c.codigo, c.nombre, c.creditos, u.nombre as docente_nombre
                FROM cursos c
                JOIN curso_estudiantes ce ON c.id = ce.curso_id
                LEFT JOIN usuarios u ON c.docente = u.id
                WHERE ce.estudiante_id = %s
            """, (estudiante_id,))
            return cur.fetchall()
    finally:
        conn.close()

def eliminar_curso(curso_id):
    """Elimina un curso por su ID."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM cursos WHERE id = %s", (curso_id,))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error eliminando curso: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

# --- TUTORIAS ---
def obtener_tutorias_por_docente(docente_id):
    """Obtiene tutorias programadas para un docente."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT t.fecha, t.tema, u.nombre as estudiante_nombre
                FROM tutorias t
                JOIN usuarios u ON t.estudiante = u.id
                WHERE t.docente = %s
                ORDER BY t.fecha
            """, (docente_id,))
            return cur.fetchall()
    finally:
        conn.close()

def obtener_tutorias_por_estudiante(estudiante_id):
    """Obtiene tutorias programadas para un estudiante."""
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT t.fecha, t.tema, u.nombre as docente_nombre
                FROM tutorias t
                JOIN usuarios u ON t.docente = u.id
                WHERE t.estudiante = %s
                ORDER BY t.fecha
            """, (estudiante_id,))
            return cur.fetchall()
    finally:
        conn.close()

def registrar_tutoria(docente_id, estudiante_id, fecha, tema):
    """Registra una tutoria (ejm: para que un docente o est la cree)."""
    conn = get_db_connection()
    if not conn: return False
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO tutorias (docente, estudiante, fecha, tema)
                VALUES (%s, %s, %s, %s)
            """, (docente_id, estudiante_id, fecha, tema))
            conn.commit()
            return True
    except Exception as e:
        print(f"Error registrando tutoria: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()
