"""
Crea un set vacío llamado etiquetas.
Agrega al menos cuatro etiquetas usando .add().
Intenta agregar una etiqueta repetida.
Muestra el set en consola.
Muestra la cantidad de etiquetas únicas usando len().
Verifica si "Python" está dentro del set usando in.
Elimina una etiqueta usando .discard().
"""

etiquetas = set()

etiquetas.add("Python")
etiquetas.add("Django")
etiquetas.add("Backend")
etiquetas.add("Blog")
etiquetas.add("Python")

print("Etiquetas:", etiquetas)
print(f"Cantidad de etiquetas únicas: {len(etiquetas)}")

if "Python" in etiquetas:
    print("El post tiene la etiqueta Python")

etiquetas.discard("Blog")

print("Etiquetas actualizadas:", etiquetas)
