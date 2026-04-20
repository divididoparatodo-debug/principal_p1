def registrar():
    usuario = input("Registre su usuario: ")
    contraseña = input("Registrar contraseña: ")
    print("REGISTRO COMPLETADO, POR FAVOR INICIE SESION")
    return usuario, contraseña


def iniciar_sesion(usuario_guardado, contraseña_guardado):
    if usuario_guardado == "":
        print("Usuario inexistente")
        return False

    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if usuario == usuario_guardado and contraseña == contraseña_guardado:
        print("Sesión iniciada correctamente BIENVENIDO")
        return True
    else:
        print("USUARIO O CONTRASEÑA INCORRECTO")
        return False