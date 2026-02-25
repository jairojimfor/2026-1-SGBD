from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.schemas import Salon, SalonCreate, SalonUpdate

router = APIRouter(prefix="/salones", tags=["Salones"])


@router.get("/", response_model=list[Salon])
async def listar_salones():
    pool = await get_pool()
    rows = await pool.fetch("SELECT * FROM sgbd.salones ORDER BY codigo_salon")
    return [dict(r) for r in rows]


@router.get("/{codigo_salon}", response_model=Salon)
async def obtener_salon(codigo_salon: str):
    pool = await get_pool()
    row = await pool.fetchrow(
        "SELECT * FROM sgbd.salones WHERE codigo_salon = $1", codigo_salon
    )
    if not row:
        raise HTTPException(status_code=404, detail="Salón no encontrado")
    return dict(row)


@router.post("/", response_model=Salon, status_code=201)
async def crear_salon(salon: SalonCreate):
    pool = await get_pool()
    try:
        row = await pool.fetchrow(
            """
            INSERT INTO sgbd.salones (codigo_salon, unidad, numero, sede)
            VALUES ($1, $2, $3, $4)
            RETURNING *
            """,
            salon.codigo_salon, salon.unidad, salon.numero, salon.sede,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return dict(row)


@router.put("/{codigo_salon}", response_model=Salon)
async def actualizar_salon(codigo_salon: str, salon: SalonUpdate):
    pool = await get_pool()
    row = await pool.fetchrow(
        """
        UPDATE sgbd.salones
        SET unidad = $1, numero = $2, sede = $3
        WHERE codigo_salon = $4
        RETURNING *
        """,
        salon.unidad, salon.numero, salon.sede, codigo_salon,
    )
    if not row:
        raise HTTPException(status_code=404, detail="Salón no encontrado")
    return dict(row)


@router.delete("/{codigo_salon}", status_code=204)
async def eliminar_salon(codigo_salon: str):
    pool = await get_pool()
    result = await pool.execute(
        "DELETE FROM sgbd.salones WHERE codigo_salon = $1", codigo_salon
    )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Salón no encontrado")
