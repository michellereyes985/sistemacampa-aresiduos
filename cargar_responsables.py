from conexion import responsablesDB

responsables = [

{
    "nombre":"L.I.A José Luis Anaya Reyes",
    "telefono":"",
    "correo":""
},

{
    "nombre":"Ing. Beatriz Téllez Salgado",
    "telefono":"",
    "correo":""
},

{
    "nombre":"Mtra. Verónica Sánchez Martínez",
    "telefono":"",
    "correo":""
},

{
    "nombre":"L.C. Sergio Sánchez Sánchez",
    "telefono":"",
    "correo":""
},

{
    "nombre":"L.A.E. Jorge Armando Salgado Ocaña",
    "telefono":"",
    "correo":""
},

{
    "nombre":"L.D. Heidy Conrado Galindo",
    "telefono":"",
    "correo":""
},

{
    "nombre":"L.P. Rosa Cayetano Cruz",
    "telefono":"",
    "correo":""
},

{
    "nombre":"L.D. Víctor Javier Martínez Sánchez",
    "telefono":"",
    "correo":""
},

{
    "nombre":"Arq. Oralia Portillo Quinero",
    "telefono":"",
    "correo":""
},

{
    "nombre":"Lic. en T. Edith Bartolo Trujillo",
    "telefono":"",
    "correo":""
}

]

for responsable in responsables:

    existe = responsablesDB.find_one(
        {"nombre":responsable["nombre"]}
    )

    if not existe:

        responsablesDB.insert_one(responsable)

print("Responsables cargados correctamente.")