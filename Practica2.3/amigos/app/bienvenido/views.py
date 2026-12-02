from . import bienvenido

@bienvenido.route("/")
def index():
    return "Hola, bienvenido a la aplicación Amigos"