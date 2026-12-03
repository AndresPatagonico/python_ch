# Creo la carpeta "data" y el archivo "posts.txt" en la carpeta raiz.
from pathlib import Path

CARPETA_DATA = Path("data")
ARCHIVO_POSTS = CARPETA_DATA / "posts.txt"


def preparar_archivos():
    CARPETA_DATA.mkdir(exist_ok=True)


def guardar_post(titulo):
    preparar_archivos()

    with open(ARCHIVO_POSTS, "a", encoding="utf-8") as archivo:
        archivo.write(titulo + "\n")


def listar_posts():
    if not ARCHIVO_POSTS.exists():
        print("Todavía no hay posts guardados.")
        return

    with open(ARCHIVO_POSTS, "r", encoding="utf-8") as archivo:
        print("Posts guardados:")

        for linea in archivo:
            titulo = linea.strip()
            print(f"- {titulo}")


guardar_post("Primeros pasos con Python")
guardar_post("Introducción a Django")
guardar_post("Archivos y rutas en Python")

listar_posts()
