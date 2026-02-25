from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.schemas import Estudiante, EstudianteCreate, EstudianteUpdate, EstudianteEstado

router = APIRouter(prefix="/estudiantes", tags=["Estudiantes"])


@router.get("/", response_model=list[Estudiante])
async def listar_estudiantes(activo: bool | None = None):
    pool = await get_pool()
    if activo is None:
        rows = await pool.fetch("SELECT * FROM sgbd.estudiantes ORDER BY codigo_estudiante")
    else:
        rows = await pool.fetch(
            "SELECT * FROM sgbd.estudiantes WHERE activo = $1 ORDER BY codigo_estudiante",
            activo,
        )
    return [dict(r) for r in rows]


@router.get("/{codigo_estudiante}", response_model=Estudiante)
async def obtener_estudiante(codigo_estudiante: str):
    pool = await get_pool()
    row = await pool.fetchrow(
        "SELECT * FROM sgbd.estudiantes WHERE codigo_estudiante = $1", codigo_estudiante
    )
    if not row:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return dict(row)


@router.post("/", response_model=Estudiante, status_code=201)
async def crear_estudiante(estudiante: EstudianteCreate):
    pool = await get_pool()
    try:
        row = await pool.fetchrow(
            """
            INSERT INTO sgbd.estudiantes (codigo_estudiante, nombre, anio_ingreso, carrera)
            VALUES ($1, $2, $3, $4)
            RETURNING *
            """,
            estudiante.codigo_estudiante, estudiante.nombre,
            estudiante.anio_ingreso, estudiante.carrera,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return dict(row)


@router.put("/{codigo_estudiante}", response_model=Estudiante)
async def actualizar_estudiante(codigo_estudiante: str, estudiante: EstudianteUpdate):
    pool = await get_pool()
    row = await pool.fetchrow(
        """
        UPDATE sgbd.estudiantes
        SET nombre = $1, anio_ingreso = $2, carrera = $3,
            fecha_modificacion = CURRENT_TIMESTAMP
        WHERE codigo_estudiante = $4
        RETURNING *
        """,
        estudiante.nombre, estudiante.anio_ingreso,
        estudiante.carrera, codigo_estudiante,
    )
    if not row:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return dict(row)


@router.patch("/{codigo_estudiante}/estado", response_model=Estudiante)
async def cambiar_estado(codigo_estudiante: str, estado: EstudianteEstado):
    pool = await get_pool()
    row = await pool.fetchrow(
        """
        UPDATE sgbd.estudiantes
        SET activo = $1, fecha_modificacion = CURRENT_TIMESTAMP
        WHERE codigo_estudiante = $2
        RETURNING *
        """,
        estado.activo, codigo_estudiante,
    )
    if not row:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return dict(row)


@router.delete("/{codigo_estudiante}", status_code=204)
async def eliminar_estudiante(codigo_estudiante: str):
    pool = await get_pool()
    result = await pool.execute(
        "DELETE FROM sgbd.estudiantes WHERE codigo_estudiante = $1", codigo_estudiante
    )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
