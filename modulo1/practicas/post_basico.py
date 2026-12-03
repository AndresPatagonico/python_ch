"""
Crea un programa llamado post_basico.py.

El programa debe pedir al usuario:

título del post,
nombre del autor,
etiqueta principal,
cantidad de vistas,
calificación promedio,
tiempo estimado de lectura.
Luego debe mostrar un resumen usando print() y f-strings.
"""

titulo = input("Título del post: ")
autor = input("Autor: ")
etiqueta_principal = input("Etiqueta Principal: ")
cant_visitas = int(input("Cantidad de visitas: "))
rating = float(input("Calificación promedio: "))
tiempo_lectura = float(input("Tiempo estimado de lectura en minutos: "))

print("----- IMPRIME -----")
print(f"Título: {titulo}")
print(f"Autor: {autor}")
print(f"Etiqueta principal: {etiqueta_principal}")
print(f"Vistas: {cant_visitas}")
print(f"Rating: {rating}")
print(f"Tiempo de lectura: {tiempo_lectura} minutos")