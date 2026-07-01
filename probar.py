from conexion import cliente

try:

    cliente.admin.command("ping")

    print("FUNCIONA")

except Exception as e:

    print(e)