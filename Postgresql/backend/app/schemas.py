from datetime import datetime, time
from pydantic import BaseModel, Field


# ── Salones ──────────────────────────────────────────────────────────────────

class SalonBase(BaseModel):
    unidad: str
    numero: str
    sede: str

class SalonCreate(SalonBase):
    codigo_salon: str

class SalonUpdate(SalonBase):
    pass

class Salon(SalonCreate):
    model_config = {"from_attributes": True}


# ── Estudiantes ───────────────────────────────────────────────────────────────

class EstudianteBase(BaseModel):
    nombre: str
    anio_ingreso: int = Field(..., gt=1900, le=2100)
    carrera: str

class EstudianteCreate(EstudianteBase):
    codigo_estudiante: str

class EstudianteUpdate(EstudianteBase):
    pass

class EstudianteEstado(BaseModel):
    activo: bool

class Estudiante(EstudianteCreate):
    activo: bool
    fecha_modificacion: datetime | None = None
    model_config = {"from_attributes": True}


# ── Materias ──────────────────────────────────────────────────────────────────

class MateriaBase(BaseModel):
    carrera: str
    nombre: str
    dias: str
    hora_inicio: time
    duracion_clase: int = Field(..., gt=0)
    semestre: int = Field(..., gt=0)
    codigo_salon: str | None = None

class MateriaCreate(MateriaBase):
    codigo_materia: str

class MateriaUpdate(MateriaBase):
    pass

class Materia(MateriaCreate):
    fecha_modificacion: datetime | None = None
    model_config = {"from_attributes": True}


# ── Inscripciones (materia_estudiante) ────────────────────────────────────────

class InscripcionBase(BaseModel):
    nota: float = Field(..., ge=0, le=5)

class InscripcionCreate(InscripcionBase):
    codigo_materia: str
    codigo_estudiante: str

class InscripcionUpdate(InscripcionBase):
    pass

class Inscripcion(InscripcionCreate):
    model_config = {"from_attributes": True}
