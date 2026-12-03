titulo_post = "Aprender Python desde cero"
vistas = 120

# print con variables
print(titulo_post)
print(vistas)

# print con textos y variables
titulo_post = "Aprender Python desde cero"
vistas = 120

print("Título del post:", titulo_post)
print("Cantidad de vistas:", vistas)

# Variables snake_case
titulo_post = "Mi primer post"
nombre_autor = "Ana Pérez"
cantidad_vistas = 350
tiempo_lectura = 4

#

titulo_post = "Introducción a Python"
nombre_autor = "Cristian"
resumen = "En este post aprenderemos qué son las variables."

print("Título:", titulo_post)
print("Autor:", nombre_autor)
print("Resumen:", resumen)

# Enteros
vistas = 250
likes = 42
comentarios = 8

print("Vistas:", vistas)
print("Likes:", likes)
print("Comentarios:", comentarios)

#float
rating = 4.7
tiempo_lectura = 5.5

print("Calificación promedio:", rating)
print("Tiempo estimado de lectura:", tiempo_lectura, "minutos")

# boolean
titulo_post = "Aprender Python"
destacado = True

print("Título:", titulo_post)
print("¿Está destacado?", destacado)

destacado = True

if destacado:
    print("El post se puede mostrar en una sección destacada.")
else:
    print("El post se muestra en el listado normal.")

# type
titulo_post = "Aprender Python"
vistas = 150
rating = 4.8
destacado = True

print(type(titulo_post))
print(type(vistas))
print(type(rating))
print(type(destacado))

# f-string
titulo_post = "Variables en Python"
autor = "Ana"
vistas = 320
rating = 4.6

print(f"El post '{titulo_post}' fue escrito por {autor}.")
print(f"Tiene {vistas} vistas y una calificación de {rating}.")

# input
nombre_autor = input("Escribe tu nombre: ")
titulo_post = input("Escribe el título del post: ")

print(f"El post '{titulo_post}' fue creado por {nombre_autor}.")
