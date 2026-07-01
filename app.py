from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
from bson.objectid import ObjectId
from conexion import *
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = "Campana2026"

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# =====================================================
# DECORADOR DE SEGURIDAD
# =====================================================
def admin_requerido(f):
    @wraps(f)
    def decorador(*args, **kwargs):
        if session.get("rol") != "admin":
            flash("Acción denegada: Solo los maestros administradores pueden realizar esta operación.")
            return redirect("/menu")
        return f(*args, **kwargs)
    return decorador

# =====================================================
# MODULO: LOGIN Y SESIONES
# =====================================================
@app.route("/")
def login():
    return render_template("login.html")

@app.route("/validar", methods=["POST"])
def validar():
    usuario = request.form["usuario"]
    password = request.form["password"]
    buscar = usuarios.find_one({"usuario": usuario, "password": password})

    if buscar:
        session["usuario"] = buscar["usuario"]
        session["nombre"] = buscar["nombre"]
        session["rol"] = buscar.get("rol", "espectador")
        return redirect("/menu")

    flash("Usuario o contraseña incorrectos")
    return redirect("/")

# =====================================================
# REGISTRO DE ESPECTADORES
# =====================================================
@app.route("/registrar", methods=["POST"])
def registrar():
    nombre = request.form["nombre"].strip()
    usuario = request.form["usuario"].strip()
    password = request.form["password"]

    existe = usuarios.find_one({"usuario": usuario})

    if existe:
        flash("Ese usuario ya existe.")
        return redirect("/")

    usuarios.insert_one({
        "nombre": nombre,
        "usuario": usuario,
        "password": password,
        "rol": "espectador"
    })

    flash("Cuenta creada correctamente. Ya puedes iniciar sesión.")
    return redirect("/")

@app.route("/cerrar")
def cerrar():
    session.clear()
    return redirect("/")

@app.route("/menu")
def menu():
    if "usuario" not in session:
        return redirect("/")
    return render_template(
        "menu.html",
        sedes=sedesDB.count_documents({}),
        responsables=responsablesDB.count_documents({}),
        actividades=actividadesDB.count_documents({}),
        evidencias=evidenciasDB.count_documents({}),
        evaluaciones=evaluacionesDB.count_documents({})
    )

# =====================================================
# APARTADO: REGISTRO DE USUARIOS DEL SISTEMA
# =====================================================
@app.route("/guardar_usuario", methods=["POST"])
@admin_requerido
def guardar_usuario():
    datos_usuario = {
        "usuario": request.form["usuario"],
        "nombre": request.form["nombre"],
        "password": request.form["password"],
        "rol": request.form["rol"]
    }
    usuarios.insert_one(datos_usuario)
    flash("Usuario del sistema registrado correctamente")
    return redirect("/menu")

# =====================================================
# APARTADO: MAESTROS RESPONSABLES
# =====================================================
@app.route("/responsables")
def responsables():
    if "usuario" not in session:
        return redirect("/")
    datos = responsablesDB.find()
    return render_template("responsables.html", responsables=datos)

@app.route("/guardar_responsable", methods=["POST"])
@admin_requerido
def guardar_responsable():
    datos = {
        "nombre": request.form["nombre"],
        "telefono": request.form["telefono"],
        "correo": request.form["correo"],
        "password": request.form["password"]
    }
    responsablesDB.insert_one(datos)
    flash("Responsable registrado correctamente")
    return redirect("/responsables")

@app.route("/editar_responsable/<id>")
@admin_requerido
def editar_responsable(id):
    dato = responsablesDB.find_one({"_id": ObjectId(id)})
    return render_template("editar_responsable.html", responsable=dato)

@app.route("/actualizar_responsable/<id>", methods=["POST"])
@admin_requerido
def actualizar_responsable(id):
    responsablesDB.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "nombre": request.form["nombre"],
            "telefono": request.form["telefono"],
            "correo": request.form["correo"],
            "password": request.form["password"]
        }}
    )
    flash("Datos del maestro actualizados correctamente")
    return redirect("/responsables")

@app.route("/eliminar_responsable/<id>")
@admin_requerido
def eliminar_responsable(id):
    responsablesDB.delete_one({"_id": ObjectId(id)})
    flash("Maestro eliminado correctamente")
    return redirect("/responsables")

# =====================================================
# APARTADO: SEDES INSTITUCIONALES
# =====================================================
@app.route("/sedes")
def sedes():
    if "usuario" not in session:
        return redirect("/")
    datos = sedesDB.find()
    return render_template("sedes.html", sedes=datos)

@app.route("/guardar_sede", methods=["POST"])
@admin_requerido
def guardar_sede():
    datos = {
        "nombre": request.form["nombre"],
        "direccion": request.form["direccion"],
        "responsable": request.form["responsable"]
    }
    sedesDB.insert_one(datos)
    flash("Sede institucional registrada con éxito")
    return redirect("/sedes")

@app.route("/eliminar_sede/<id>")
@admin_requerido
def eliminar_sede(id):
    sedesDB.delete_one({"_id": ObjectId(id)})
    flash("Sede eliminada del sistema")
    return redirect("/sedes")

# =====================================================
# APARTADO: ACTIVIDADES CRONOGRAMA
# =====================================================
@app.route("/actividades")
def actividades():
    if "usuario" not in session:
        return redirect("/")
    return render_template("actividades.html", actividades=actividadesDB.find())

# =====================================================
# APARTADO: EVIDENCIAS
# =====================================================
@app.route("/evidencias")
def evidencias():
    if "usuario" not in session:
        return redirect("/")
    datos = evidenciasDB.find()
    lista_actividades = actividadesDB.find()
    return render_template("evidencias.html", evidencias=datos, actividades=lista_actividades)

@app.route("/guardar_evidencia", methods=["POST"])
def guardar_evidencia():
    imagen = ""
    if "imagen" in request.files:
        archivo = request.files["imagen"]
        if archivo.filename != "":
            if allowed_file(archivo.filename):
                nombre = secure_filename(archivo.filename)
                archivo.save(os.path.join(app.config["UPLOAD_FOLDER"], nombre))
                imagen = nombre

    datos = {
        "actividad": request.form["actividad"],
        "descripcion": request.form["descripcion"],
        "fecha": request.form["fecha"],
        "imagen": imagen
    }
    evidenciasDB.insert_one(datos)
    flash("Evidencia vinculada correctamente")
    return redirect("/evidencias")

@app.route("/eliminar_evidencia/<id>")
@admin_requerido
def eliminar_evidencia(id):
    evidenciasDB.delete_one({"_id": ObjectId(id)})
    flash("Evidencia eliminada")
    return redirect("/evidencias")

# =====================================================
# APARTADO: EVALUACIONES (RELACIÓN DINÁMICA)
# =====================================================
@app.route("/evaluaciones")
def evaluaciones():
    if "usuario" not in session:
        return redirect("/")
    datos = evaluacionesDB.find()
    return render_template(
        "evaluaciones.html",
        evaluaciones=datos,
        actividades=actividadesDB.find(),
        maestros=responsablesDB.find(),
        sedes=sedesDB.find()
    )

@app.route("/guardar_evaluacion", methods=["POST"])
def guardar_evaluacion():
    datos = {
        "actividad": request.form["actividad"],
        "responsable": request.form["responsable"],
        "sede": request.form["sede"],
        "calificacion": request.form["calificacion"],
        "estado": request.form["estado"],
        "comentarios": request.form["comentarios"]
    }
    evaluacionesDB.insert_one(datos)
    flash("Evaluación registrada bajo rúbrica oficial")
    return redirect("/evaluaciones")

@app.route("/eliminar_evaluacion/<id>")
@admin_requerido
def eliminar_evaluacion(id):
    evaluacionesDB.delete_one({"_id": ObjectId(id)})
    flash("Evaluación removida")
    return redirect("/evaluaciones")

# =====================================================
# APARTADO: REPORTES Y MÉTRICAS
# =====================================================
@app.route("/reportes")
def reportes():
    if "usuario" not in session:
        return redirect("/")

    totalActividades = actividadesDB.count_documents({})
    realizadas = actividadesDB.count_documents({"estado": "Realizada"})
    pendientes = actividadesDB.count_documents({"estado": "Pendiente"})
    porcentaje = 0

    if totalActividades > 0:
        porcentaje = round((realizadas / totalActividades) * 100)

    return render_template(
        "reportes.html",
        realizadas=realizadas,
        pendientes=pendientes,
        evidencias=evidenciasDB.count_documents({}),
        evaluaciones=evaluacionesDB.count_documents({}),
        porcentaje=porcentaje
    )

# =====================================================
# SEEDER AUTOMÁTICO DE BASE DE DATOS
# =====================================================
def precargar_datos_sistema():
    print("[Base de Datos] Sincronizando y depurando lista de docentes del PEC...")
    
    if usuarios.count_documents({}) == 0:
        usuarios.insert_many([
            {"usuario": "admin", "password": "123", "nombre": "Administrador General", "rol": "admin"},
            {"usuario": "maestro", "password": "123", "nombre": "Docente Planta", "rol": "admin"},
            {"usuario": "alumno", "password": "123", "nombre": "Alumno Espectador", "rol": "espectador"}
        ])

    responsablesDB.drop() 
    
    responsablesDB.insert_many([
        {"nombre": "L.I.A. José Luis Anaya Reyes", "telefono": "7226847389", "correo": "jose.anaya@plantel.edu", "password": "prof_anaya_123"},
        {"nombre": "Ing. Beatriz Téllez Salgado", "telefono": "7221049281", "correo": "beatriz.tellez@plantel.edu", "password": "prof_beatriz_123"},
        {"nombre": "Mtra. Verónica Sánchez Martínez", "telefono": "7225839201", "correo": "veronica.sanchez@plantel.edu", "password": "prof_vero_123"},
        {"nombre": "L.C. Sergio Sánchez Sánchez", "telefono": "7229402912", "correo": "sergio.sanchez@plantel.edu", "password": "prof_sergio_123"},
        {"nombre": "L.A.E. Jorge Armando Salgado Ocaña", "telefono": "7224820192", "correo": "jorge.salgado@plantel.edu", "password": "prof_jorge_123"},
        {"nombre": "L.D. Heidy Conrado Galindo", "telefono": "7223940192", "correo": "heidy.conrado@plantel.edu", "password": "prof_heidy_123"},
        {"nombre": "L.P. Rosa Cayetano Cruz", "telefono": "7223019284", "correo": "rosa.cayetano@plantel.edu", "password": "prof_rosa_123"},
        {"nombre": "L.D. Víctor Javier Martínez Sánchez", "telefono": "7220192843", "correo": "victor.martinez@plantel.edu", "password": "prof_victor_123"},
        {"nombre": "Arq. Oralia Portillo Quintero", "telefono": "7224920155", "correo": "oralia.portillo@plantel.edu", "password": "prof_oralia_123"},
        {"nombre": "Lic. en T. Edith Bartolo Trujillo", "telefono": "7228301940", "correo": "edith.bartolo@plantel.edu", "password": "prof_edith_123"}
    ])
    print("[Base de Datos] ¡Docentes únicos inicializados con éxito!")

if __name__ == "__main__":
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    precargar_datos_sistema()
    app.run(debug=True)