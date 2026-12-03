# Creo la carpeta "data" y el archivo "posts.txt" en la carpeta modulo5.
from pathlib import Path

BASE_DIR = Path(__file__).parent
CARPETA_DATA = BASE_DIR / "data"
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


def buscar_post(termino):
    resultados = []

    if not ARCHIVO_POSTS.exists():
        return resultados

    with open(ARCHIVO_POSTS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            titulo = linea.strip()

            if termino.lower() in titulo.lower():
                resultados.append(titulo)

    return resultados


guardar_post("Primeros pasos con Python")
guardar_post("Introducción a Django")
guardar_post("Manejo de rutas con pathlib")

listar_posts()

print("\nResultados de búsqueda:")
resultados = buscar_post("python")

for resultado in resultados:
    print(f"- {resultado}")


"""
Método	    Para qué sirve
.exists()	Verifica si la ruta existe
.is_file()	Verifica si es un archivo
.is_dir()	Verifica si es una carpeta
.mkdir()	Crea una carpeta
.name	    Devuelve el nombre del archivo o carpeta
.suffix	    Devuelve la extensión del archivo
.parent	    Devuelve la carpeta contenedora
"""