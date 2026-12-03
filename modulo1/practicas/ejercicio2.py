# TODO: Crea una tupla llamada 'blog_config' con tres datos: 
# 1. El nombre del blog (str)
# 2. La versión actual (str)
# 3. El año de inicio (int)
blog_config = ("Mi primer blog","1.0",2026)

# TODO: Desempaqueta la tupla en tres variables: 'nombre', 'version' y 'anio'
nombre = blog_config[0]
version= blog_config[1]
anio= blog_config[2]

# Imprimimos los resultados
print("Configuración cargada:")
# print(nombre, version, anio)

print("Nombre del blog:", blog_config[0])
print("Version:", blog_config[1])
print("Año:", blog_config[2])

print("Nombre del blog: ", blog_config[0], " Version: ", blog_config[1], "Año: ", blog_config[2])

# TODO: Escribe un comentario explicando por qué usamos una tupla aquí 
# y no una lista para estos datos de configuración.