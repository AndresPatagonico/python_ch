"""
Pre entrega 2
"""

# 1. Un DICCIONARIO llamado perfil_autor.
## Este diccionario debe representar los datos principales de un autor del blog.
perfil_autor = {
    "nombre": "Ana Lopez",
    "bio": "Desarrolladora web y creadora de contenido sobre programación",
    "especialidad": "Python y DJango",
    "redes_sociales": ["@ana_dev", "@ana_python"]
}

# 2. Una TUPLA llamada estados_post
## Esta tupla debe contener los estados posibles de una publicacion.
estados_post = ("borrador", "publicado", "archivado")

# 3. Un SET llamado etiquetas_blog
## Este set debe guardar etiquetas generales relacionadas al blog.
etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}

# 4. Una LISTA llamada posts
## Esta lista debe contener al menos 3 diccionarios.
posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": estados_post[1] #"publicado"
    },
    {
        "id": 2,
        "titulo": "Que es Django",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": estados_post[0] #"borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos con diccionarios",
        "autor": perfil_autor,
        "tags": ["Python", "Diccionarios"],
        "estado": estados_post[2] #"archivado"
    }
]

# Verificacion de datos.
print("Autor del segundo post:", posts[1]["autor"]["nombre"])
print("Lista de posts guardados:")
print(posts)

# Set y tupla
print("Etiquetas unicas del blog -> Set: ", etiquetas_blog)
print("Estados posibles -> Tupla: ", estados_post)
