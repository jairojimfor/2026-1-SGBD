from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.schemas import Inscripcion, InscripcionCreate, InscripcionUpdate

router = APIRouter(prefix="/inscripciones", tags=["Inscripciones"])


@router.get("/", response_model=list[Inscripcion])
async def listar_inscripciones():
    pool = await get_pool()
    rows = await pool.fetch(
        "SELECT * FROM sgbd.materia_estudiante ORDER BY codigo_materia, codigo_estudiante"
    )
    return [dict(r) for r in rows]


@router.get("/estudiante/{codigo_estudiante}", response_model=list[Inscripcion])
async def inscripciones_por_estudiante(codigo_estudiante: str):
    pool = await get_pool()
    rows = await pool.fetch(
        "SELECT * FROM sgbd.materia_estudiante WHERE codigo_estudiante = $1",
        codigo_estudiante,
    )
    return [dict(r) for r in rows]


@router.get("/materia/{codigo_materia}", response_model=list[Inscripcion])
async def inscripciones_por_materia(codigo_materia: str):
    pool = await get_pool()
    rows = await pool.fetch(
        "SELECT * FROM sgbd.materia_estudiante WHERE codigo_materia = $1",
        codigo_materia,
    )
    return [dict(r) for r in rows]


@router.post("/", response_model=Inscripcion, status_code=201)
async def crear_inscripcion(inscripcion: InscripcionCreate):
    pool = await get_pool()
    try:
        row = await pool.fetchrow(
            """
            INSERT INTO sgbd.materia_estudiante (codigo_materia, codigo_estudiante, nota)
            VALUES ($1, $2, $3)
            RETURNING *
            """,
            inscripcion.codigo_materia, inscripcion.codigo_estudiante, inscripcion.nota,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return dict(row)


@router.put("/{codigo_materia}/{codigo_estudiante}", response_model=Inscripcion)
async def actualizar_nota(
    codigo_materia: str, codigo_estudiante: str, datos: InscripcionUpdate
):
    pool = await get_pool()
    row = await pool.fetchrow(
        """
        UPDATE sgbd.materia_estudiante
        SET nota = $1
        WHERE codigo_materia = $2 AND codigo_estudiante = $3
        RETURNING *
        """,
        datos.nota, codigo_materia, codigo_estudiante,
    )
    if not row:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    return dict(row)


@router.delete("/{codigo_materia}/{codigo_estudiante}", status_code=204)
async def eliminar_inscripcion(codigo_materia: str, codigo_estudiante: str):
    pool = await get_pool()
    result = await pool.execute(
        """
        DELETE FROM sgbd.materia_estudiante
        WHERE codigo_materia = $1 AND codigo_estudiante = $2
        """,
        codigo_materia, codigo_estudiante,
    )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
