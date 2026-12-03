def buscar_por_titulo(posts, termino):
    resultados = []

    for post in posts:
        titulo = post["titulo"].lower()

        if termino.lower() in titulo:
            resultados.append(post)

    return resultados


def filtrar_por_tag(posts, tag):
    resultados = []

    for post in posts:
        if tag in post["tags"]:
            resultados.append(post)

    return resultados
