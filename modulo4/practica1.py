
# Quitar espacios en blanco.
titulo = "   mi primer post   "

titulo_limpio = titulo.strip()
print("Titulo: ", titulo)
print("Titulo limpio: ", titulo_limpio)
print("-----------------------------------")

# Cantidad de caracteres.
print("Cantidad de caracteres: ", len(titulo_limpio))
print("-----------------------------------")

# Tipos de datos.
edad = input("Ingresá tu edad: ")

print(type(edad))
print("Tipo de dato convertido: ", type(int(edad)))
print("-----------------------------------")
