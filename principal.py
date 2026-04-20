from autenticacion import registrar, iniciar_sesion
from menu import menu_usuario

print("BIENVENIDO A LA PAGINA")

usuario_guardado = ""
contraseña_guardado = ""

app_activa = True
sesion_iniciada = False

while app_activa:

    if not sesion_iniciada:
        opcion = input("INICIAR SESION / REGISTRAR / SALIR: ").lower()

        if opcion == "registrar":
            usuario_guardado, contraseña_guardado = registrar()

        elif opcion == "iniciar sesion":
            sesion_iniciada = iniciar_sesion(usuario_guardado, contraseña_guardado)

        elif opcion == "salir":
            print("Cerrando aplicación...")
            app_activa = False

        else:
            print("Opción inválida")

    else:
        sesion_iniciada = menu_usuario()