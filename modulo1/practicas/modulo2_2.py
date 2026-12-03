# Nuestra base de datos en memoria
posts = [
    {"titulo": "Introducción a Python", "autor": "Ana", "estado": "publicado"},
    {"titulo": "Django para principiantes", "autor": "Luis", "estado": "borrador"},
    {"titulo": "Listas y Diccionarios", "autor": "Ana", "estado": "publicado"},
    {"titulo": "Mi primer despliegue", "autor": "Marta", "estado": "publicado"},
]

# Buscar posts por título
keyword = "django"

print(f"\nBuscando: {keyword}")

#  Crea una lista para guardar los resultados
resultados = []

#  Recorre los posts con un bucle for
for post in posts:
    #  Obtén el título del post y conviértelo a minúsculas
    titulo_minusculas = post["titulo"].lower()

#  Convierte keyword a minúsculas
keyword_minusculas= keyword.lower()
#  Verifica si keyword está dentro del título
if keyword_minusculas in titulo_minusculas:
    #  Si coincide, agrega el post a la lista de resultados
    resultados.append(post)

#  Si hay resultados, muéstralos en pantalla
if resultados:
    #  Recorre la lista de resultados
    for post in resultados:
        #  Imprime el título, autor y estado de cada post
        print(f" Titulo: {post['titulo']} - Autor: {post['autor']} - Estado: {post['estado']}")
#  Si no hay resultados, muestra un mensaje de "No encontrado"
else:
    print("No encontrado")

# Filtrar posts publicados por autor
nombre_autor = "Ana"

print(f"\n Filtrando publicados de: {nombre_autor}")

#  Crea una lista para guardar los posts filtrados
posts_filtrados = []
#  Recorre los posts con un bucle for
for post in posts:
    #  Obtén el autor del post
    autor_post = post["autor"]
    #  Obtén el estado del post
    estado_post = post["estado"]
    #  Verifica usando and:
    # 1. Que el autor coincida con nombre_autor
    # 2. Que el estado sea "publicado"
    if autor_post == nombre_autor and estado_post == 'publicado':
        #  Si cumple ambas condiciones, agrega el post a la lista de filtrados
        posts_filtrados.append(post)

#  Si hay posts filtrados, muéstralos en pantalla
if posts_filtrados:
    #  Recorre la lista de posts filtrados
    for post in posts_filtrados:
        #  Imprime el título, autor y estado de cada post
        print(f" Titulo: {post['titulo']} - Autor: {post['autor']} - Estado: {post['estado']}")
#  Si no hay posts filtrados, muestra un mensaje indicando que no se encontraron resultados
else:
    print("No se encontraron resultados")