# Lista de publicaciones del blog disponible en memoria
posts = [
    {"titulo": "Mi primer post"     , "autor": "Ana"    , "contenido": "¡Hola mundo!"},
    {"titulo": "Pensamientos"       , "autor": "Luis"   , "contenido": ""},
    {"titulo": "Python es genial"   , "autor": "Ana"    , "contenido": "Aprendiendo bucles."},
    {"titulo": "Sin título"         , "autor": "Carlos" , "contenido": "Contenido sin encabezado."}
]

print("--- LISTADO DE POSTS ---")

# TODO: Recorre la lista de posts usando enumerate para tener un índice que empiece en 1
for indice, post in enumerate(posts, start=1):
    
    # TODO: Si el contenido del post (post["contenido"]) está vacío (""),
    # usa la palabra clave 'continue' para saltar este post
    if post["contenido"]=="":
        continue
    
    # TODO: Muestra el número de post, el título y el autor
    print(f"{indice}. Titulo: {post['titulo']} - Autor: {post['autor']}")
    
"""
Correcciones del bot.

Eliminá o reescribí los comentarios `# TODO:` que quedaron en el código, ya que la tarea está resuelta y esos comentarios corresponden a la plantilla original.

Preguntar a Ticher
Opcional: podés separar el título y el autor en dos líneas dentro del `print` para que el listado se lea más claro.

"""
    