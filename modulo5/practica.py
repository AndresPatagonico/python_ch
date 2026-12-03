# Variables globales
nombre_blog = "Mi Blog de Python"

def guardar_post(titulo, contenido):
    """
    Debe abrir 'blog_posts.txt' en modo append ('a') y escribir
    una línea con el formato 'titulo | contenido'.
    No olvides el salto de línea \n al final.
    """
    with open('blog_posts.txt', 'a', encoding='utf-8') as archivo:
        archivo.write(f"{titulo} | {contenido}\n")

def listar_posts():
    """
    Debe abrir 'blog_posts.txt' en modo lectura ('r'),
    recorrer sus líneas y mostrarlas en la consola.
    """
    try:
        with open('blog_posts.txt', 'r', encoding='utf-8') as archivo:
            print("--- LISTADO DE POSTS DESDE EL ARCHIVO ---")
            for linea in archivo:
                # Usamos .strip() para limpiar los saltos de línea adicionales al imprimir
                print(linea.strip())
    except FileNotFoundError:
        print("Todavía no hay un archivo de posts guardados.")

# Prueba tus funciones
guardar_post("Aprendiendo Python", "Hoy aprendí a manejar archivos.")
listar_posts()

"""
Correcciones:
Si bien el manejo de 'FileNotFoundError' es bueno, podrías considerar agregar un error general de I/O (`Exception`) en la lectura para casos de errores de permisos o disco.

Para optimizar aún más el `listar_posts`, podés explorar la validación de si el archivo existe antes de intentar el bloque 'try' (aunque tu 'try' ya lo resuelve, es un estilo de codificación muy usado).
"""