from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import get_pool, close_pool
from app.routers import salones, estudiantes, materias, inscripciones


@asynccontextmanager
async def lifespan(app: FastAPI):
    await get_pool()
    yield
    await close_pool()


app = FastAPI(
    title="SGBD API",
    description="Backend para el sistema de gestión de estudiantes, materias y salones",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(salones.router)
app.include_router(estudiantes.router)
app.include_router(materias.router)
app.include_router(inscripciones.router)


@app.get("/", tags=["Health"])
async def root():
    return {"status": "ok", "message": "SGBD API corriendo"}
