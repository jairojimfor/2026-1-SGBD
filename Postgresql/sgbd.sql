-- Crear esquema
CREATE SCHEMA IF NOT EXISTS sgbd;

-- Tabla de estudiantes
CREATE TABLE IF NOT EXISTS sgbd.estudiantes (
    codigo_estudiante VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    anio_ingreso INTEGER NOT NULL CHECK (anio_ingreso > 1900 AND anio_ingreso <= 2100),
    carrera VARCHAR(100) NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de salones
CREATE TABLE IF NOT EXISTS sgbd.salones (
    codigo_salon VARCHAR(20) PRIMARY KEY,
    unidad VARCHAR(50) NOT NULL,
    numero VARCHAR(20) NOT NULL,
    sede VARCHAR(100) NOT NULL
);

-- Tabla de materias
CREATE TABLE IF NOT EXISTS sgbd.materias (
    codigo_materia VARCHAR(20) PRIMARY KEY,
    carrera VARCHAR(100) NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    dias VARCHAR(50) NOT NULL,
    hora_inicio TIME NOT NULL,
    duracion_clase INTEGER NOT NULL CHECK (duracion_clase > 0),
    semestre INTEGER NOT NULL CHECK (semestre > 0),
    codigo_salon VARCHAR(20),
    fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (codigo_salon) REFERENCES sgbd.salones(codigo_salon) ON DELETE SET NULL
);

-- Tabla de relación materia-estudiante (inscripciones)
CREATE TABLE IF NOT EXISTS sgbd.materia_estudiante (
    codigo_materia VARCHAR(20) NOT NULL,
    codigo_estudiante VARCHAR(20) NOT NULL,
    nota NUMERIC(3,2) NOT NULL CHECK (nota >= 0 AND nota <= 5),
    PRIMARY KEY (codigo_materia, codigo_estudiante),
    FOREIGN KEY (codigo_materia) REFERENCES sgbd.materias(codigo_materia) ON DELETE CASCADE,
    FOREIGN KEY (codigo_estudiante) REFERENCES sgbd.estudiantes(codigo_estudiante) ON DELETE CASCADE
);

-- -- Índices para mejorar el rendimiento
-- CREATE INDEX IF NOT EXISTS idx_materia_estudiante_estudiante ON sgbd.materia_estudiante(codigo_estudiante);
-- CREATE INDEX IF NOT EXISTS idx_materia_salon_materia ON sgbd.materias(codigo_salon);
