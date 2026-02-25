from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.schemas import Materia, MateriaCreate, MateriaUpdate

router = APIRouter(prefix="/materias", tags=["Materias"])


@router.get("/", response_model=list[Materia])
async def listar_materias(carrera: str | None = None, semestre: int | None = None):
    pool = await get_pool()
    query = "SELECT * FROM sgbd.materias WHERE TRUE"
    params = []
    if carrera is not None:
        params.append(carrera)
        query += f" AND carrera = ${len(params)}"
    if semestre is not None:
        params.append(semestre)
        query += f" AND semestre = ${len(params)}"
    query += " ORDER BY codigo_materia"
    rows = await pool.fetch(query, *params)
    return [dict(r) for r in rows]


@router.get("/{codigo_materia}", response_model=Materia)
async def obtener_materia(codigo_materia: str):
    pool = await get_pool()
    row = await pool.fetchrow(
        "SELECT * FROM sgbd.materias WHERE codigo_materia = $1", codigo_materia
    )
    if not row:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    return dict(row)


@router.post("/", response_model=Materia, status_code=201)
async def crear_materia(materia: MateriaCreate):
    pool = await get_pool()
    try:
        row = await pool.fetchrow(
            """
            INSERT INTO sgbd.materias
                (codigo_materia, carrera, nombre, dias, hora_inicio,
                 duracion_clase, semestre, codigo_salon)
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
            RETURNING *
            """,
            materia.codigo_materia, materia.carrera, materia.nombre,
            materia.dias, materia.hora_inicio, materia.duracion_clase,
            materia.semestre, materia.codigo_salon,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return dict(row)


@router.put("/{codigo_materia}", response_model=Materia)
async def actualizar_materia(codigo_materia: str, materia: MateriaUpdate):
    pool = await get_pool()
    row = await pool.fetchrow(
        """
        UPDATE sgbd.materias
        SET carrera = $1, nombre = $2, dias = $3, hora_inicio = $4,
            duracion_clase = $5, semestre = $6, codigo_salon = $7,
            fecha_modificacion = CURRENT_TIMESTAMP
        WHERE codigo_materia = $8
        RETURNING *
        """,
        materia.carrera, materia.nombre, materia.dias, materia.hora_inicio,
        materia.duracion_clase, materia.semestre, materia.codigo_salon,
        codigo_materia,
    )
    if not row:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    return dict(row)


@router.delete("/{codigo_materia}", status_code=204)
async def eliminar_materia(codigo_materia: str):
    pool = await get_pool()
    result = await pool.execute(
        "DELETE FROM sgbd.materias WHERE codigo_materia = $1", codigo_materia
    )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Materia no encontrada")


@router.get("/{codigo_materia}/estudiantes")
async def estudiantes_de_materia(codigo_materia: str):
    pool = await get_pool()
    rows = await pool.fetch(
        """
        SELECT e.*, me.nota
        FROM sgbd.estudiantes e
        JOIN sgbd.materia_estudiante me USING (codigo_estudiante)
        WHERE me.codigo_materia = $1
        ORDER BY e.nombre
        """,
        codigo_materia,
    )
    return [dict(r) for r in rows]
