def menu_usuario():
    print("=== MENU USUARIO ===")
    print("1. Ver perfil")
    print("2. Cerrar sesión")

    opcion = input("Seleccione una opción: ")

    if opcion == "2":
        print("Sesión cerrada")
        return False

    return True