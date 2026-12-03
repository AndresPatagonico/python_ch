# Variables globales
nombre_blog = "Mi Blog de Python"
total_posts = 0

posts = [
    {"titulo": "Aprender Python", "contenido": "Python es genial..."},
    {"titulo": "Django para Principiantes", "contenido": "Creando apps web..."},
    {"titulo": "Funciones y Scope", "contenido": "Entendiendo el retorno..."}
]

def procesar_titulos(lista_posts):
    # TODO: Crea una lista vacía llamada 'titulos_limpios'
    titulos_limpios = []
    # TODO: Recorre lista_posts, limpia los títulos (lower) y guárdalos
    for post in lista_posts:
        titulos_limpios.append(post["titulo"].lower())

    # TODO: Calcula la cantidad con len()
    registros = len(titulos_limpios)
    
    # TODO: Retorna la cantidad y la lista de títulos (retorno múltiple)
    return registros, titulos_limpios

def actualizar_blog():
    # TODO: Indica que usarás la variable global 'total_posts'
    global total_posts
    # TODO: Llama a procesar_titulos pasando la lista 'posts' 
    # y captura los dos valores que retorna
    total_registros, titulos_limpios = procesar_titulos(posts)
    
    # TODO: Asigna la cantidad recibida a la variable global total_posts
    total_posts = total_registros
    
    # Shadowing: Crea una variable local 'nombre_blog' con otro nombre
    # y observa qué pasa al imprimirla fuera.
    nombre_blog = "Creo que quiere decir ASIGNARLE Otro nombre"
    print("El nombre del blog es ", nombre_blog)
    
    return total_posts

# Llamada final y prints para verificar
actualizar_blog()
print(f"Total posts en el sistema: {total_posts}")
print("O tal vez el nombre del blog es ", nombre_blog)