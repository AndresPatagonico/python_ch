"""
import json
import os

class Post:
    def __init__(self, titulo, contenido, autor):
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor

    def to_dict(self):
        # TODO: Retorna un diccionario con los atributos del post
        pass

DATABASE_FILE = "blog_data.json"

def guardar_posts(lista_posts):
    ### Convierte objetos a diccionarios y los guarda en el archivo JSON.
    # TODO: Genera una lista de diccionarios usando to_dict()
    # TODO: Usa json.dump() para escribir en DATABASE_FILE
    pass

def cargar_posts():
    ### Lee el JSON y devuelve una lista de objetos Post.
    if not os.path.exists(DATABASE_FILE):
        return []
    
    # TODO: Abre el archivo, usa json.load() y convierte los 
    # diccionarios de vuelta a instancias de Post()
    return []

# Prueba tu código
mis_posts = cargar_posts()
print(f"Posts actuales: {len(mis_posts)}")
# Agrega un post de prueba y guarda...
"""

"""
Correcciones:
Usá DATABASE_FILE en lugar del string literal "blog_data.json" dentro de las funciones para mantener una única fuente de verdad del nombre del archivo.
Opcional: envolvés json.load en un try/except (json.JSONDecodeError, IOError) para evitar que la app se rompa si el archivo está corrupto.
"""

import json
import os

class Post:
    def __init__(self, titulo, contenido, autor):
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor

    def to_dict(self):
        # A: Retorna un diccionario con los atributos del post
        return {"titulo":self.titulo, "contenido":self.contenido, "autor":self.autor}

DATABASE_FILE = "blog_data.json"

def guardar_posts(lista_posts):
    """Convierte objetos a diccionarios y los guarda en el archivo JSON."""
    # B: Genera una lista de diccionarios usando to_dict()
    lista_diccionarios = []
    for post in lista_posts:
        lista_diccionarios.append(post.to_dict())
    # C: Usa json.dump() para escribir en DATABASE_FILE
    with open("blog_data.json", "w", encoding="utf-8") as archivo:
        json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)

def cargar_posts():
    """Lee el JSON y devuelve una lista de objetos Post."""
    if not os.path.exists(DATABASE_FILE):
        return []
    
    # D: Abre el archivo, usa json.load() y convierte los diccionarios de vuelta a instancias de Post()
    with open("blog_data.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    
    posts = []
    for item in datos:
        nuevo_post = Post(item["titulo"], item["contenido"], item["autor"])
        posts.append(nuevo_post)
    return posts


# Cargar posts existentes
mis_posts = cargar_posts()
print(f"Posts iniciales en la base: {len(mis_posts)}")

# Crear y agregar un nuevo post
nuevo_post = Post("Persistencia en JSON", "Guardando objetos en archivos", "Andrés")
mis_posts.append(nuevo_post)

# Guardar la lista actualizada
guardar_posts(mis_posts)

# Volver a cargar para confirmar que persistió en el .json
posts_actualizados = cargar_posts()
print(f"Posts en la base después de guardar: {len(posts_actualizados)}")

for p in posts_actualizados:
    print(f"- {p.titulo} (Autor: {p.autor})")