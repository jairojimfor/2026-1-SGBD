import random
from datetime import datetime, timedelta

# Semilla para reproducibilidad
SEED = 42
random.seed(SEED)

# Configuración
NUM_ESTUDIANTES = 200
NUM_MATERIAS = 50
NUM_SALONES = 30
NUM_INSCRIPCIONES = 800

# Datos base
CARRERAS = [
    'Ingeniería de Sistemas', 'Ingeniería Industrial', 'Medicina',
    'Derecho', 'Administración de Empresas', 'Contaduría', 'Economía',
    'Psicología', 'Arquitectura', 'Ingeniería Civil'
]

NOMBRES = ['Juan', 'María', 'Carlos', 'Ana', 'Luis', 'Carmen', 'Pedro', 'Sofía',
           'Diego', 'Laura', 'Andrés', 'Valentina', 'Miguel', 'Camila', 'José',
           'Daniela', 'Alejandro', 'Paula', 'Fernando', 'Gabriela', 'Roberto',
           'Isabella', 'David', 'Lucía', 'Daniel', 'Mariana', 'Javier', 'Valeria',
           'Ricardo', 'Fernanda', 'Eduardo', 'Natalia', 'Jorge', 'Catalina',
           'Manuel', 'Victoria', 'Antonio', 'Juliana', 'Francisco', 'Andrea',
           'Sergio', 'Diana', 'Raúl', 'Carolina', 'Alberto', 'Elena', 'Mario',
           'Patricia', 'Enrique', 'Sandra']

APELLIDOS = ['García', 'Rodríguez', 'López', 'Martínez', 'Pérez', 'González',
             'Sánchez', 'Ramírez', 'Torres', 'Flores', 'Rivera', 'Gómez',
             'Díaz', 'Reyes', 'Cruz', 'Morales', 'Ortiz', 'Gutiérrez',
             'Chávez', 'Ramos', 'Ruiz', 'Mendoza', 'Jiménez', 'Castillo',
             'Álvarez', 'Moreno', 'Romero', 'Herrera', 'Aguilar', 'Vásquez']

MATERIAS_POR_CARRERA = {
    'Ingeniería de Sistemas': ['Programación I', 'Bases de Datos', 'Redes', 'Algoritmos', 'Ingeniería de Software'],
    'Ingeniería Industrial': ['Estadística', 'Optimización', 'Gestión de Producción', 'Ergonomía', 'Calidad'],
    'Medicina': ['Anatomía', 'Fisiología', 'Bioquímica', 'Farmacología', 'Patología'],
    'Derecho': ['Derecho Constitucional', 'Derecho Civil', 'Derecho Penal', 'Derecho Laboral', 'Derecho Comercial'],
    'Administración de Empresas': ['Marketing', 'Finanzas', 'Gestión Humana', 'Estrategia', 'Contabilidad'],
    'Contaduría': ['Contabilidad Financiera', 'Auditoría', 'Tributación', 'Costos', 'Normas Internacionales'],
    'Economía': ['Microeconomía', 'Macroeconomía', 'Econometría', 'Economía Internacional', 'Historia Económica'],
    'Psicología': ['Psicología General', 'Desarrollo Humano', 'Psicología Social', 'Psicopatología', 'Neurociencia'],
    'Arquitectura': ['Diseño Arquitectónico', 'Historia de la Arquitectura', 'Construcción', 'Urbanismo', 'Estructuras'],
    'Ingeniería Civil': ['Mecánica de Suelos', 'Estructuras', 'Hidráulica', 'Vías', 'Construcción']
}

SEDES = ['Sede Principal', 'Sede Norte', 'Sede Sur', 'Sede Centro']
UNIDADES = ['Edificio A', 'Edificio B', 'Edificio C', 'Edificio D', 'Bloque 1', 'Bloque 2']
DIAS_SEMANA = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado']

# Listas para almacenar los datos generados
estudiantes_data = []
materias_data = []
salones_data = []
materia_estudiante_data = []

# Generadores de IDs únicos
estudiante_ids = set()
materia_ids = set()
salon_ids = set()

def generar_codigo_estudiante():
    while True:
        anio = random.randint(2018, 2024)
        numero = random.randint(1000, 9999)
        codigo = f"EST{anio}{numero}"
        if codigo not in estudiante_ids:
            estudiante_ids.add(codigo)
            return codigo

def generar_codigo_materia():
    while True:
        carrera_idx = random.randint(1, len(CARRERAS))
        materia_idx = random.randint(1, 99)
        codigo = f"MAT{carrera_idx:02d}{materia_idx:02d}"
        if codigo not in materia_ids:
            materia_ids.add(codigo)
            return codigo

def generar_codigo_salon():
    while True:
        sede_idx = random.randint(1, len(SEDES))
        numero = random.randint(101, 999)
        codigo = f"SLN{sede_idx}{numero}"
        if codigo not in salon_ids:
            salon_ids.add(codigo)
            return codigo

def generar_nombre_completo():
    nombre = random.choice(NOMBRES)
    apellido1 = random.choice(APELLIDOS)
    apellido2 = random.choice(APELLIDOS)
    return f"{nombre} {apellido1} {apellido2}"

def generar_dias_clase():
    num_dias = random.randint(1, 3)
    dias_seleccionados = random.sample(DIAS_SEMANA, num_dias)
    return ', '.join(dias_seleccionados)

def generar_hora_inicio():
    hora = random.randint(7, 18)
    return f"{hora:02d}:00:00"

def generar_fecha_modificacion():
    """Genera una fecha aleatoria de modificación en los últimos 2 años"""
    dias_atras = random.randint(0, 730)
    fecha = datetime(2024, 1, 1) + timedelta(days=dias_atras)
    return fecha.strftime('%Y-%m-%d %H:%M:%S')

def escribir_archivo_sql(nombre_archivo, contenido):
    with open(nombre_archivo, 'w', encoding='utf-8') as f:
        f.write(contenido)
    print(f"✓ Archivo generado: {nombre_archivo}")

# Generar salones primero (las materias referencian salones)
sql_salones = "-- Datos para tabla salones\n"
sql_salones += "--" + "="*60 + "\n\n"
for i in range(NUM_SALONES):
    codigo = generar_codigo_salon()
    unidad = random.choice(UNIDADES)
    numero = f"{random.randint(101, 999)}"
    sede = random.choice(SEDES)

    salones_data.append({
        'codigo': codigo,
        'unidad': unidad,
        'numero': numero,
        'sede': sede
    })

    sql_salones += f"INSERT INTO sgbd.salones (codigo_salon, unidad, numero, sede)\n"
    sql_salones += f"VALUES ('{codigo}', '{unidad}', '{numero}', '{sede}');\n\n"

escribir_archivo_sql('salones.sql', sql_salones)

# Generar estudiantes
sql_estudiantes = "-- Datos para tabla estudiantes\n"
sql_estudiantes += "--" + "="*60 + "\n\n"
for i in range(NUM_ESTUDIANTES):
    codigo = generar_codigo_estudiante()
    nombre = generar_nombre_completo()
    anio_ingreso = int(codigo[3:7])
    carrera = random.choice(CARRERAS)
    activo = random.choices([True, False], weights=[85, 15])[0]
    fecha_mod = generar_fecha_modificacion()

    estudiantes_data.append({
        'codigo': codigo,
        'nombre': nombre,
        'anio_ingreso': anio_ingreso,
        'carrera': carrera,
        'activo': activo,
        'fecha_modificacion': fecha_mod
    })

    activo_sql = 'TRUE' if activo else 'FALSE'
    sql_estudiantes += f"INSERT INTO sgbd.estudiantes (codigo_estudiante, nombre, anio_ingreso, carrera, activo, fecha_modificacion)\n"
    sql_estudiantes += f"VALUES ('{codigo}', '{nombre}', {anio_ingreso}, '{carrera}', {activo_sql}, '{fecha_mod}');\n\n"

escribir_archivo_sql('estudiantes.sql', sql_estudiantes)

# Generar materias (con salon asignado directamente)
sql_materias = "-- Datos para tabla materias\n"
sql_materias += "--" + "="*60 + "\n\n"
for i in range(NUM_MATERIAS):
    codigo = generar_codigo_materia()
    carrera = random.choice(CARRERAS)
    nombre = random.choice(MATERIAS_POR_CARRERA[carrera])
    dias = generar_dias_clase()
    hora_inicio = generar_hora_inicio()
    duracion = random.choice([60, 90, 120, 180])
    semestre = random.randint(1, 10)
    salon = random.choice(salones_data)
    fecha_mod = generar_fecha_modificacion()

    materias_data.append({
        'codigo': codigo,
        'carrera': carrera,
        'nombre': nombre,
        'dias': dias,
        'hora_inicio': hora_inicio,
        'duracion': duracion,
        'semestre': semestre,
        'codigo_salon': salon['codigo'],
        'fecha_modificacion': fecha_mod
    })

    sql_materias += f"INSERT INTO sgbd.materias (codigo_materia, carrera, nombre, dias, hora_inicio, duracion_clase, semestre, codigo_salon, fecha_modificacion)\n"
    sql_materias += f"VALUES ('{codigo}', '{carrera}', '{nombre}', '{dias}', '{hora_inicio}', {duracion}, {semestre}, '{salon['codigo']}', '{fecha_mod}');\n\n"

escribir_archivo_sql('materias.sql', sql_materias)

# Generar inscripciones
sql_materia_estudiante = "-- Datos para tabla materia_estudiante\n"
sql_materia_estudiante += "--" + "="*60 + "\n\n"
inscripciones_set = set()

for i in range(NUM_INSCRIPCIONES):
    materia = random.choice(materias_data)
    estudiantes_misma_carrera = [e for e in estudiantes_data if e['carrera'] == materia['carrera']]

    if estudiantes_misma_carrera:
        estudiante = random.choice(estudiantes_misma_carrera)
    else:
        estudiante = random.choice(estudiantes_data)

    llave = (materia['codigo'], estudiante['codigo'])

    if llave not in inscripciones_set:
        inscripciones_set.add(llave)
        nota = round(random.uniform(0.0, 5.0), 2)

        materia_estudiante_data.append({
            'codigo_materia': materia['codigo'],
            'codigo_estudiante': estudiante['codigo'],
            'nota': nota
        })

        sql_materia_estudiante += f"INSERT INTO sgbd.materia_estudiante (codigo_materia, codigo_estudiante, nota)\n"
        sql_materia_estudiante += f"VALUES ('{materia['codigo']}', '{estudiante['codigo']}', {nota});\n\n"

escribir_archivo_sql('materia_estudiante.sql', sql_materia_estudiante)

# Crear archivo con todos los inserts (orden respeta FKs: salones -> materias -> estudiantes -> inscripciones)
sql_todos = "-- INSERTS COMPLETOS PARA LA BASE DE DATOS\n"
sql_todos += f"-- Semilla de generación: {SEED}\n"
sql_todos += "--" + "="*60 + "\n\n"
sql_todos += "-- 1. SALONES\n"
sql_todos += sql_salones + "\n"
sql_todos += "-- 2. ESTUDIANTES\n"
sql_todos += sql_estudiantes + "\n"
sql_todos += "-- 3. MATERIAS\n"
sql_todos += sql_materias + "\n"
sql_todos += "-- 4. MATERIA_ESTUDIANTE\n"
sql_todos += sql_materia_estudiante

escribir_archivo_sql('todos_los_inserts.sql', sql_todos)

# Crear archivo resumen
resumen = "="*60 + "\n"
resumen += "RESUMEN DE DATOS GENERADOS\n"
resumen += "="*60 + "\n\n"
resumen += f"Semilla utilizada (SEED): {SEED}\n\n"
resumen += f"Estudiantes: {len(estudiantes_data)}\n"
resumen += f"  - Activos:   {sum(1 for e in estudiantes_data if e['activo'])}\n"
resumen += f"  - Inactivos: {sum(1 for e in estudiantes_data if not e['activo'])}\n"
resumen += f"Materias:   {len(materias_data)}\n"
resumen += f"Salones:    {len(salones_data)}\n"
resumen += f"Inscripciones: {len(materia_estudiante_data)}\n\n"
resumen += "="*60 + "\n"
resumen += "ESTADÍSTICAS DE CONSISTENCIA\n"
resumen += "="*60 + "\n\n"
carreras_estudiantes = set(e['carrera'] for e in estudiantes_data)
carreras_materias = set(m['carrera'] for m in materias_data)
carreras_compartidas = carreras_estudiantes & carreras_materias
resumen += f"Carreras con estudiantes y materias: {len(carreras_compartidas)}\n"
promedio_notas = sum(me['nota'] for me in materia_estudiante_data) / len(materia_estudiante_data) if materia_estudiante_data else 0
resumen += f"Promedio general de notas: {promedio_notas:.2f}\n\n"
resumen += "="*60 + "\n"
resumen += "ARCHIVOS GENERADOS\n"
resumen += "="*60 + "\n\n"
resumen += "1. salones.sql          - Inserts para tabla salones\n"
resumen += "2. estudiantes.sql      - Inserts para tabla estudiantes\n"
resumen += "3. materias.sql         - Inserts para tabla materias\n"
resumen += "4. materia_estudiante.sql - Inserts para tabla materia_estudiante\n"
resumen += "5. todos_los_inserts.sql - Todos los inserts en un solo archivo\n"

with open('resumen.txt', 'w', encoding='utf-8') as f:
    f.write(resumen)

print(f"✓ Archivo generado: resumen.txt")
print("\n" + "="*60)
print(f"GENERACIÓN COMPLETADA  (semilla: {SEED})")
print("="*60)
