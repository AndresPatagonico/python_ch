def crear_separador():
    return "-" * 40


def formatear_post(post):
    tags_crudos = post.get("tags", [])
    # Valida que tags_crudos sea una lista o un set.
    if isinstance(tags_crudos, (list, set)):
        tags = ", ".join(post["tags"])
    else:
        tags = "Tags no validos"

    autor_data = post.get("autor")
    # Valido que autor_data sea un diccionario.
    if isinstance(autor_data, dict):
        nombre_autor = autor_data.get("nombre", "Desconocido")
    else:
        nombre_autor = "Autor no valido."

    return f"""
Título: {post.get("titulo", "Sin titulo")}
Autor: {nombre_autor}
Estado: {post.get("estado", "Desconocido")}
Etiquetas: {tags}
"""


def listar_posts(lista_posts):
    for post in lista_posts:
        print(crear_separador())
        print(formatear_post(post))
