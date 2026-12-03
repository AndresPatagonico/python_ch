perfil_autor = {
    "nombre": "Lucía Dev",
    "bio": "Programadora Python y creadora de contenido sobre desarrollo web.",
    "especialidad": "Django",
    "redes_sociales": ["@luciadev", "linkedin.com/in/luciadev"],
    "articulos_publicados": 4,
    "activo": True
}

print("----- PERFIL DEL AUTOR -----")
print(f"Nombre: {perfil_autor['nombre']}")
print(f"Bio: {perfil_autor['bio']}")
print(f"Especialidad: {perfil_autor['especialidad']}")
print(f"Primera red social: {perfil_autor['redes_sociales'][0]}")
print(f"Artículos publicados: {perfil_autor['articulos_publicados']}")
print(f"Activo: {perfil_autor['activo']}")

print("----")

post = {
    "titulo": "Introducción a diccionarios",
    "vistas": 250,
    "rating": 4.8,
    "estado": "publicado",
    "autor": {
        "nombre": "Lucía Dev",
        "especialidad": "Django",
        "redes_sociales": ["@luciadev", "linkedin.com/in/luciadev"]
    }
}

print("----- DETALLE DEL POST -----")
print(f"Título: {post['titulo']}")
print(f"Estado: {post['estado']}")
print(f"Vistas: {post['vistas']}")
print(f"Rating: {post['rating']}")
print(f"Autor: {post['autor']['nombre']}")
print(f"Especialidad del autor: {post['autor']['especialidad']}")
print(f"Red principal: {post['autor']['redes_sociales'][0]}")
