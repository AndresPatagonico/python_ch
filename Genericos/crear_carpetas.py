import os
# Crea carpetas de la 1 a la 12
for i in range(1, 13):
    nombre_carpeta = f"modulo{i}"
    os.makedirs(nombre_carpeta, exist_ok=True)
    print(f"Carpeta creada: {nombre_carpeta}")

print("¡Todas las carpetas creadas con éxito!")