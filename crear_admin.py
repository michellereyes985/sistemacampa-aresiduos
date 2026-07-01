from conexion import usuarios

usuario = {

    "nombre": "Administrador",

    "usuario": "admin",

    "password": "admin123"

}

existe = usuarios.find_one({

    "usuario": "admin"

})

if existe:

    print("El usuario administrador ya existe.")

else:

    usuarios.insert_one(usuario)

    print("Administrador creado correctamente.")