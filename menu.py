def menu_usuario():
    print("=== MENU USUARIO ===")
    print("1. PROYECTOS")
    print("2. TABLAS")
    print("3. VARIABLES")
    print("4. MOSTRAR")
    print("5. ESTADISTICAS")
    print("6. SALIR")

    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            print("Generación y gestión de proyectos.")
        case "2":
            print("creación y modificación de tablas.")
        case "3": 
            print("Creación, carga y modificación de variables.")
        case "4":
            print("Mostrar por pantalla información disponible en una tabla.")
        case "5":
            print("Conteos o frecuencias. Máximos y mínimos. Medidas de tendenciacentral:" \
            " promedios aritméticos y geométricos. Medidas de dispersión." \
            " Medidas deposición")
        case "6":
            print("Finalizar la ejecución del programa.")
            return False
        case _:
            print("opccion invalida")

    return True