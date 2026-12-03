import json
import os
from blog.modelos import Post

# Calcula la ruta absoluta de 'blog_consola/' tomando la ubicación de este archivo
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_FILE = os.path.join(BASE_DIR, "posts.json")

def cargar_posts():
    if not os.path.exists(DATABASE_FILE):
        return []
    
    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            if not isinstance(datos, list):
                return []
            return [Post.from_dict(item) for item in datos]
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def guardar_posts(blog):
    lista_diccionarios = blog.to_list_of_dicts()
    with open(DATABASE_FILE, "w", encoding="utf-8") as archivo:
        json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)