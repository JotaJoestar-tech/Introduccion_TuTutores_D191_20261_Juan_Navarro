import os
import psycopg2
from psycopg2.extras import RealDictCursor

# Conexión a Supabase Postgres
DB_URL = "postgresql://postgres.pgrqnodaegzadklkiztz:d201TtgjA2oOTlLt@aws-0-us-west-2.pooler.supabase.com:6543/postgres"

def get_db_connection():
    """Retorna una conexión a la base de datos de Supabase."""
    try:
        conn = psycopg2.connect(DB_URL)
        return conn
    except Exception as e:
        print(f"Error conectando a la base de datos: {e}")
        return None

def init_db():
    """Crea las tablas en la base de datos si no existen."""
    conn = get_db_connection()
    if conn is None:
        return
    
    try:
        with conn.cursor() as cur:
            # Tabla usuarios
            cur.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id SERIAL PRIMARY KEY,
                    usuario VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(100) NOT NULL,
                    rol VARCHAR(20) NOT NULL,
                    nombre VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL,
                    matricula VARCHAR(50),
                    departamento VARCHAR(50)
                );
            """)
            
            # Tabla cursos
            cur.execute("""
                CREATE TABLE IF NOT EXISTS cursos (
                    id SERIAL PRIMARY KEY,
                    codigo VARCHAR(20) UNIQUE NOT NULL,
                    nombre VARCHAR(100) NOT NULL,
                    docente INT REFERENCES usuarios(id),
                    creditos INT NOT NULL
                );
            """)
            
            # Tabla tutorias
            cur.execute("""
                CREATE TABLE IF NOT EXISTS tutorias (
                    id SERIAL PRIMARY KEY,
                    docente INT REFERENCES usuarios(id),
                    estudiante INT REFERENCES usuarios(id),
                    fecha TIMESTAMP NOT NULL,
                    tema VARCHAR(100) NOT NULL
                );
            """)
            
            # Tabla curso_estudiantes (intermedia)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS curso_estudiantes (
                    id SERIAL PRIMARY KEY,
                    curso_id INT REFERENCES cursos(id),
                    estudiante_id INT REFERENCES usuarios(id),
                    UNIQUE(curso_id, estudiante_id)
                );
            """)
            
            conn.commit()
            print("Base de datos inicializada correctamente.")
    except Exception as e:
        print(f"Error inicializando la base de datos: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
