from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Cargar variables del archivo .env
load_dotenv()

# URI de MongoDB Atlas
MONGO_URI = os.getenv("MONGO_URI")

# Conexión
cliente = MongoClient(MONGO_URI)

# Base de datos
db = cliente["CampanaAmbiental"]

# Colecciones
usuarios = db["usuarios"]
sedesDB = db["sedes"]
responsablesDB = db["responsables"]
actividadesDB = db["actividades"]
evidenciasDB = db["evidencias"]
evaluacionesDB = db["evaluaciones"]

print("✅ Conectado correctamente a MongoDB Atlas")