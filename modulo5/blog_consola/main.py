from blog import (
    posts,
    listar_posts,
    validar_post,
    buscar_por_titulo,
    filtrar_por_tag
)

print("TODOS LOS POSTS")
listar_posts(posts)

print("\nBUSCAR POSTS POR TÍTULO")
resultados = buscar_por_titulo(posts, "python")
listar_posts(resultados)

print("\nFILTRAR POSTS POR TAG")
posts_python = filtrar_por_tag(posts, "Python")
listar_posts(posts_python)

print("\nVALIDAR POSTS")
for post in posts:
    errores = validar_post(post)

    if len(errores) == 0:
        print(f"El post '{post['titulo']}' es válido.")
    else:
        print(f"El post con ID {post['id']} tiene errores:")

        for error in errores:
            print(f"- {error}")
