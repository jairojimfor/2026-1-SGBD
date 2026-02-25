# SGBD API

Backend para el sistema de gestión de estudiantes, materias y salones, construido con FastAPI y PostgreSQL.

## Requisitos

- Python 3.11+
- PostgreSQL con el esquema `sgbd` creado (`sgbd.sql`)

## Instalación

```bash
cd backend
pip install -r requirements.txt
```

## Configuración

Edita el archivo `.env` con las credenciales de tu base de datos:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=postgres
```

## Correr el servidor

```bash
uvicorn app.main:app --reload
```

La API queda disponible en `http://localhost:8000`.
La documentación interactiva (Swagger) en `http://localhost:8000/docs`.

## Endpoints

### Salones

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/salones/` | Listar todos los salones |
| GET | `/salones/{codigo_salon}` | Obtener un salón |
| POST | `/salones/` | Crear un salón |
| PUT | `/salones/{codigo_salon}` | Actualizar un salón |
| DELETE | `/salones/{codigo_salon}` | Eliminar un salón |

### Estudiantes

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/estudiantes/` | Listar estudiantes (acepta `?activo=true/false`) |
| GET | `/estudiantes/{codigo_estudiante}` | Obtener un estudiante |
| POST | `/estudiantes/` | Crear un estudiante |
| PUT | `/estudiantes/{codigo_estudiante}` | Actualizar un estudiante |
| PATCH | `/estudiantes/{codigo_estudiante}/estado` | Cambiar estado activo/inactivo |
| DELETE | `/estudiantes/{codigo_estudiante}` | Eliminar un estudiante |

### Materias

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/materias/` | Listar materias (acepta `?carrera=` y `?semestre=`) |
| GET | `/materias/{codigo_materia}` | Obtener una materia |
| POST | `/materias/` | Crear una materia |
| PUT | `/materias/{codigo_materia}` | Actualizar una materia |
| DELETE | `/materias/{codigo_materia}` | Eliminar una materia |
| GET | `/materias/{codigo_materia}/estudiantes` | Listar estudiantes inscritos con su nota |

### Inscripciones

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/inscripciones/` | Listar todas las inscripciones |
| POST | `/inscripciones/` | Crear una inscripción |
| GET | `/inscripciones/estudiante/{codigo_estudiante}` | Inscripciones de un estudiante |
| GET | `/inscripciones/materia/{codigo_materia}` | Inscripciones de una materia |
| PUT | `/inscripciones/{codigo_materia}/{codigo_estudiante}` | Actualizar nota |
| DELETE | `/inscripciones/{codigo_materia}/{codigo_estudiante}` | Eliminar inscripción |

## Estructura del proyecto

```
backend/
├── .env
├── requirements.txt
├── README.md
└── app/
    ├── main.py
    ├── config.py
    ├── database.py
    ├── schemas.py
    └── routers/
        ├── salones.py
        ├── estudiantes.py
        ├── materias.py
        └── inscripciones.py
```
