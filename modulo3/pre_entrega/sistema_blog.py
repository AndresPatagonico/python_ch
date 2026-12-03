# 1. Debés crear el código de un programa llamado: sistema_blog.py

# 2. Un diccionario llamado perfil_autor.

# 3. Una tupla llamada estados_post.

# 4. Un set llamado etiquetas_blog.

# 5. Una lista llamada posts con al menos 3 diccionarios.

""""
id"
"titulo"
"contenido"
"autor"
"tags"
"estado"

Importante: la clave "autor" no debe ser un texto simple, sino que debe usar el diccionario perfil_autor.

"""

perfil_autor = {
    "nombre": "Ana López",
    "bio": "Desarrolladora web y creadora de contenido sobre programación.",
    "especialidad": "Python y Django",
    "redes_sociales": ["@ana_dev", "@ana_python"]
}

estados_post = ("borrador", "publicado", "archivado")

etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}

posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "En este post veremos cómo empezar a programar con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Qué es Django",
        "contenido": "Django es un framework web creado con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos con listas",
        "contenido": "Las listas permiten guardar varios elementos en una sola variable.",
        "autor": perfil_autor,
        "tags": ["Python", "Listas"],
        "estado": "archivado"
    }
]

while True:
    print("<--- MENÚ DEL BLOG --->")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Salir")
    print("-----------------------")
    
    opcion = input("Selecciona una opción: ")
    
    if opcion == "1":
        print("--- Posts disponibles ---")
        for post in posts:
            print(f"- {post['titulo']} | Autor: {post['autor']['nombre']} | Estado: {post['estado']}")

    elif opcion == "2":
        busqueda_titulo = input("Buscar por titulo: ").lower().strip()
        encontrado = False

        for post in posts:
            titulo_post = post["titulo"].lower()
            if busqueda_titulo in titulo_post:
                print(f"{post['titulo']} (Autor: {post['autor']['nombre']})")
                encontrado = True

        if not encontrado:
            print("Titulo no encontrado.")
    elif opcion == "3":
        busqueda_tag = input("Buscar por tag: ").lower().strip()
        encontrado = False

        for post in posts:
            tags_post = [t.lower() for t in post["tags"]]
            if busqueda_tag in tags_post:
                print(f" {post['titulo']}")
                encontrado = True

        if not encontrado:
            print("Tag no encontrado.")
    elif opcion == "4":
        print("Gracias vuelvas prontos")
        break
    else:
        print("Opcion no disponible")