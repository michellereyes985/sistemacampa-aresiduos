# precargar_pec.py
from conexion import *
from bson.objectid import ObjectId

print("Iniciando precarga del proyecto PEC...")

# 1. REGISTRO DE MAESTROS (Como Administradores y Responsables)
maestros_data = [    {"nombre": "Luis Anaya Reyna", "usuario": "luis.anaya", "correo": "luis.anaya@plantel.edu", "telefono": "7120000001"},
    {"nombre": "Beatriz Téllez Salgado", "usuario": "beatriz.tellez", "correo": "beatriz.tellez@plantel.edu", "telefono": "7120000002"},
    {"nombre": "Verónica Sánchez Martínez", "usuario": "veronica.sanchez", "correo": "veronica.sanchez@plantel.edu", "telefono": "7120000003"},
    {"nombre": "Sergio Sánchez Sánchez", "usuario": "sergio.sanchez", "correo": "sergio.sanchez@plantel.edu", "telefono": "7120000004"},
    {"nombre": "Jorge Armando Salgado Ocaña", "usuario": "jorge.salgado", "correo": "jorge.salgado@plantel.edu", "telefono": "7120000005"},
    {"nombre": "Rosa Cayetano Cruz", "usuario": "rosa.cayetano", "correo": "rosa.cayetano@plantel.edu", "telefono": "7120000006"},
    {"nombre": "Víctor Javier Martínez", "usuario": "victor.martinez", "correo": "victor.martinez@plantel.edu", "telefono": "7120000007"},
    {"nombre": "Edith Bartolo Trujillo", "usuario": "edith.bartolo", "correo": "edith.bartolo@plantel.edu", "telefono": "7120000008"},
    {"nombre": "Docentes del Componente Fundamental", "usuario": "docentes.fundamental", "correo": "fundamental@plantel.edu", "telefono": "7120000009"}
]

# Insertar en la colección de usuarios (para el Login) y en responsablesDB
for m in maestros_data:
    # Cuenta de acceso
    if not usuarios.find_one({"usuario": m["usuario"]}):
        usuarios.insert_one({
            "nombre": m["nombre"],
            "usuario": m["usuario"],
            "password": "PecPassword2026",  # Contraseña provisional para todos
            "rol": "admin"  # <--- TODOS ACCEDEN COMO ADMINISTRADORES
        })
    
    # Registro como responsable de actividades
    if not responsablesDB.find_one({"nombre": m["nombre"]}):
        responsablesDB.insert_one({
            "nombre": m["nombre"],
            "telefono": m["telefono"],
            "correo": m["correo"]
        })

print("-> Maestros registrados exitosamente como Administradores.")

# 2. REGISTRO DE ACTIVIDADES INSTITUCIONALES (DE CAJÓN)
# Se marcan con "fija": True y estado inicial "Pendiente"
actividades_pec = [
    {
        "actividad": "Sistema de información de la campaña (Bases de datos)",
        "descripcion": "Se plantea un sistema para registrar sedes, actividades, responsables, evidencias y evaluación de la campaña.",
        "fecha": "2026-03-26",
        "sede": "Cabecera Municipal",
        "responsable": "Luis Anaya Reyna",
        "estado": "Pendiente",
        "falta_por_hacer": "Desplegar sistema y bases de datos iniciales.",
        "fija": True
    },
    {
        "actividad": "Investigación de procesos químicos cotidianos",
        "descripcion": "Investigar y analizar los efectos químicos asociados a la acumulación de basura (gases, contaminación) y su impacto en la salud.",
        "fecha": "2026-03-06",
        "sede": "Cabecera Municipal",
        "responsable": "Beatriz Téllez Salgado",
        "estado": "Pendiente",
        "falta_por_hacer": "Cuadro explicativo de procesos químicos.",
        "fija": True
    },
    {
        "actividad": "Diseño de Eslogan y Logotipo Digital",
        "descripcion": "Crear y elegir la tipografía, diseño de eslogan y logotipo que identifique la campaña. Aplicar psicología del color.",
        "fecha": "2026-03-13",
        "sede": "Cabecera Municipal",
        "responsable": "Verónica Sánchez Martínez, Sergio Sánchez Sánchez, Jorge Armando Salgado Ocaña",
        "estado": "Pendiente",
        "falta_por_hacer": "Entrega de logotipo y eslogan en formato digital.",
        "fija": True
    },
    {
        "actividad": "Investigación documental sobre la separación de residuos",
        "descripcion": "Investigación y análisis sobre cómo la separación adecuada de residuos aporta a la promoción de la conciencia ambiental.",
        "fecha": "2026-03-27",
        "sede": "Cabecera Municipal",
        "responsable": "Rosa Cayetano Cruz",
        "estado": "Pendiente",
        "falta_por_hacer": "Desarrollo del tríptico informativo (Las 3R).",
        "fija": True
    },
    {
        "actividad": "Creación de Video Digital para Tik Tok",
        "descripcion": "Elaboración de contenido audiovisual dinámico sobre las prácticas actuales de manejo de residuos y evolución tecnológica.",
        "fecha": "2026-03-27",
        "sede": "Cabecera Municipal",
        "responsable": "Beatriz Téllez Salgado",
        "estado": "Pendiente",
        "falta_por_hacer": "Grabación y edición final del video.",
        "fija": True
    },
    {
        "actividad": "Creación de sketches (Guion escrito)",
        "descripcion": "Creación de sketchs, guiones y comparativas para comprender la sensibilidad frente a las condiciones iniciales y relación ambiental.",
        "fecha": "2026-03-27",
        "sede": "Cabecera Municipal",
        "responsable": "Víctor Javier Martínez",
        "estado": "Pendiente",
        "falta_por_hacer": "Guion escrito estructurado para el sketch.",
        "fija": True
    },
    {
        "actividad": "Creación de sketches (Puesta en escena)",
        "descripcion": "Ensayo del sketch en versión español/inglés, elaboración de la escenografía utilería para la presentación presencial.",
        "fecha": "2026-03-27",
        "sede": "Cabecera Municipal",
        "responsable": "Edith Bartolo Trujillo",
        "estado": "Pendiente",
        "falta_por_hacer": "Ensayos generales y montaje de escenografía.",
        "fija": True
    },
    {
        "actividad": "Creación de herramientas de observación",
        "descripcion": "Diseño y creación de un formato/guía de observación para registrar las actividades comunitarias realizadas.",
        "fecha": "2026-04-30",
        "sede": "Cabecera Municipal",
        "responsable": "Rosa Cayetano Cruz",
        "estado": "Pendiente",
        "falta_por_hacer": "Diseño del formato final de registro.",
        "fija": True
    },
    {
        "actividad": "Carga de datos de la campaña",
        "descripcion": "Alimentar el sistema con los datos reales recopilados: sedes, fichas, actividades mediante Altas/Bajas/Cambios.",
        "fecha": "2026-04-30",
        "sede": "Cabecera Municipal",
        "responsable": "Luis Anaya Reyna",
        "estado": "Pendiente",
        "falta_por_hacer": "Captura de sentencias INSERT/UPDATE/DELETE.",
        "fija": True
    },
    {
        "actividad": "Aplicar técnicas de comunicación y gestión",
        "descripcion": "Gestión de las instancias donde se realizará la campaña cuidando incluir oficios de autorización formal firmados.",
        "fecha": "2026-04-30",
        "sede": "Cabecera Municipal",
        "responsable": "Verónica Sánchez Martínez, Sergio Sánchez Sánchez, Jorge Armando Salgado Ocaña",
        "estado": "Pendiente",
        "falta_por_hacer": "Oficio de autorización entregado y firmado.",
        "fija": True
    },
    {
        "actividad": "Planeación y Layout de Eventos Empresariales",
        "descripcion": "Planeación del evento, público, convocatoria, programa, mensaje central, logística de materiales y roles de responsabilidad.",
        "fecha": "2026-05-04",
        "sede": "Cabecera Municipal",
        "responsable": "Verónica Sánchez Martínez, Sergio Sánchez Sánchez, Jorge Armando Salgado Ocaña",
        "estado": "Pendiente",
        "falta_por_hacer": "Maquetación y layout del evento.",
        "fija": True
    },
    {
        "actividad": "Formatos promocionales y publicitarios",
        "descripcion": "Elaborar el cronograma de difusión, elegir el canal presencial o digital y adaptar el mensaje publicitario de concientización.",
        "fecha": "2026-05-15",
        "sede": "Cabecera Municipal",
        "responsable": "Verónica Sánchez Martínez, Sergio Sánchez Sánchez, Jorge Armando Salgado Ocaña",
        "estado": "Pendiente",
        "falta_por_hacer": "Diseño de formatos publicitarios impresos/digitales.",
        "fija": True
    },
    {
        "actividad": "Presentación de campaña en Preescolar y Primaria",
        "descripcion": "Ejecución presencial de la campaña de manejo de residuos orientada a niños de nivel básico.",
        "fecha": "2026-05-25",
        "sede": "Escuelas Locales",
        "responsable": "Docentes del Componente Fundamental",
        "estado": "Pendiente",
        "falta_por_hacer": "Presentaciones dinámicas y material didáctico infantil.",
        "fija": True
    },
    {
        "actividad": "Presentación de campaña en Secundaria y Preparatoria",
        "descripcion": "Difusión comunitaria y escolar enfocada a adolescentes sobre la importancia de la separación de desechos.",
        "fecha": "2026-06-12",
        "sede": "Escuelas Locales",
        "responsable": "Docentes del Componente Fundamental",
        "estado": "Pendiente",
        "falta_por_hacer": "Pláticas de concientización y dinámicas juveniles.",
        "fija": True
    },
    {
        "actividad": "Aplicación de instrumento evaluativo",
        "descripcion": "Recopilación de feedback social mediante un instrumento para medir el impacto de la educación ambiental en la cabecera.",
        "fecha": "2026-06-26",
        "sede": "Cabecera Municipal",
        "responsable": "Rosa Cayetano Cruz",
        "estado": "Pendiente",
        "falta_por_hacer": "Aplicación del cuestionario/instrumento diseñado.",
        "fija": True
    },
    {
        "actividad": "Integración y reporte final del sistema NoSQL",
        "descripcion": "Integrar SQL para el esquema operativo y NoSQL para evidencias/feedback. Generar reporte estadístico y conclusiones de impacto.",
        "fecha": "2026-06-26",
        "sede": "Cabecera Municipal",
        "responsable": "Luis Anaya Reyna",
        "estado": "Pendiente",
        "falta_por_hacer": "Reporte final y capturas completas integradas.",
        "fija": True
    }
]

# Insertar actividades si no existen por título
for act in actividades_pec:
    if not actividadesDB.find_one({"actividad": act["actividad"]}):
        actividadesDB.insert_one(act)

print("-> Todas las actividades institucionales del PEC han sido blindadas de cajón.")
print("Proceso de precarga completado con éxito.")