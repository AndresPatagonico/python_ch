perfil_autor = {
    "nombre": "Andres Code",
    "bio": "Desarrollador Python interesado en educación y tecnología.",
    "especialidad": "Backend",
    "redes_sociales": ["@andrescode", "linkedin.com/in/andrescode"],
    "articulos_publicados": 6,
    "activo": True
}

print("----- PERFIL DEL AUTOR -----")
print(f"Nombre: {perfil_autor['nombre']}")
print(f"Especialidad: {perfil_autor['especialidad']}")
print(f"Primera red social: {perfil_autor['redes_sociales'][0]}")
print(f"Artículos publicados: {perfil_autor['articulos_publicados']}")


blog = [
    {
        "titulo": "Variables en Python",
        "autor": "Ana",
        "estado": "publicado",
        "vistas": 120
    },
    {
        "titulo": "Listas en Python",
        "autor": "Beto",
        "estado": "borrador",
        "vistas": 95
    },
    {
        "titulo": "Diccionarios en Python",
        "autor": "Carla",
        "estado": "publicado",
        "vistas": 180
    }
]

print("----- POSTS DEL BLOG -----")

for post in blog:
    print(f"{post['titulo']} - Autor: {post['autor']} - Estado: {post['estado']} - Vistas: {post['vistas']}")

