-- Tabla usuarios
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

-- Tabla cursos
CREATE TABLE IF NOT EXISTS cursos (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(20) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    docente INT REFERENCES usuarios(id) ON DELETE SET NULL,
    creditos INT NOT NULL
);

-- Tabla tutorias
CREATE TABLE IF NOT EXISTS tutorias (
    id SERIAL PRIMARY KEY,
    docente INT REFERENCES usuarios(id) ON DELETE CASCADE,
    estudiante INT REFERENCES usuarios(id) ON DELETE CASCADE,
    fecha TIMESTAMP NOT NULL,
    tema VARCHAR(100) NOT NULL
);

-- Tabla curso_estudiantes (intermedia)
CREATE TABLE IF NOT EXISTS curso_estudiantes (
    id SERIAL PRIMARY KEY,
    curso_id INT REFERENCES cursos(id) ON DELETE CASCADE,
    estudiante_id INT REFERENCES usuarios(id) ON DELETE CASCADE,
    UNIQUE(curso_id, estudiante_id)
);
-- (Opcional) Creación de usuarios de prueba
INSERT INTO usuarios (usuario, password, rol, nombre, email) 
VALUES ('admin', 'admin123', 'administrador', 'Super Admin', 'admin@sstutores.com') 
ON CONFLICT (usuario) DO NOTHING;

INSERT INTO usuarios (usuario, password, rol, nombre, email, departamento) 
VALUES ('docente01', 'doce1234', 'docente', 'Profesor Einstein', 'einstein@sstutores.com', 'Fisica') 
ON CONFLICT (usuario) DO NOTHING;

INSERT INTO usuarios (usuario, password, rol, nombre, email, matricula) 
VALUES ('estudiante01', 'estu1234', 'estudiante', 'Juan Perez', 'juan@sstutores.com', 'A01234567') 
ON CONFLICT (usuario) DO NOTHING;
