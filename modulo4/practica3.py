def crear_post(titulo, contenido, estado, calificacion):
    es_valido, mensaje = validar_post(titulo, contenido, estado, calificacion)

    if not es_valido:
        print(mensaje)
        return None

    nuevo_post = {
        "titulo": titulo.strip(),
        "contenido": contenido.strip(),
        "estado": estado.strip(),
        "calificacion": calificacion
    }

    return nuevo_post

def validar_post(titulo, contenido, estado, calificacion):
    estados_permitidos = ["borrador", "publicado", "archivado"]

    titulo = titulo.strip()
    contenido = contenido.strip()
    estado = estado.strip()

    if titulo == "":
        return False, "Error: el título no puede estar vacío."

    if len(titulo) < 3:
        return False, "Error: el título debe tener al menos 3 caracteres."

    if len(titulo) > 100:
        return False, "Error: el título no puede superar los 100 caracteres."

    if contenido == "":
        return False, "Error: el contenido no puede estar vacío."

    if len(contenido) < 10:
        return False, "Error: el contenido debe tener al menos 10 caracteres."

    if estado not in estados_permitidos:
        return False, "Error: el estado no está permitido."

    if not isinstance(calificacion, int):
        return False, "Error: la calificación debe ser un número entero."

    if calificacion < 1 or calificacion > 5:
        return False, "Error: la calificación debe estar entre 1 y 5."

    return True, "Post válido."

es_valido, mensaje = validar_post(
    "Funciones en Python",
    "En esta unidad aprendemos a validar datos.",
    "publicado",
    5
)

post = crear_post(
    "Aprendiendo validaciones",
    "Validar datos nos ayuda a evitar errores.",
    "publicado",
    4
)

post = crear_post(
    "",
    "Validar datos nos ayuda a evitar errores(2).",
    "publicado",
    3
)

print(post)
