"""
# 1. Define la clase Usuario con nombre y email
class Usuario:
    def __init__(self, nombre, email):
        # TODO: Inicializa los atributos
        pass

    def presentarse(self):
        # TODO: Devuelve un saludo que incluya el nombre
        return ""

# 2. Define la clase Post con titulo, contenido y autor
class Post:
    def __init__(self, titulo, contenido, autor):
        # TODO: Inicializa los atributos
        pass

    def resumen(self):
        # TODO: Devuelve una frase con el titulo y el nombre del autor
        return ""

# 3. Crea una instancia de Usuario y una de Post, luego imprime sus métodos
# usuario_ejemplo = ...
# post_ejemplo = ...
"""

"""
Correcciones:
Revisá el criterio "Métodos de instancia y comportamiento del objeto": Buen trabajo: creaste métodos de instancia que usan `self` y los atributos internos para producir un resultado. Para que el comportamiento sea más expresivo y demuestre mejor el estado del objeto, podés aprovechar más atributos: por ejemplo, incluir `self.email` en `presentarse` y usar `self.contenido` en `resumen` (recortando el texto como en la consigna sugerida).
Revisá el criterio "Atributos del objeto y representación del dominio": Elegiste atributos coherentes con el contexto del blog y con nombres claros. El acceso mediante notación de punto es correcto. Podés enriquecer el modelo relacionando `Post.autor` con una instancia de `Usuario` en lugar de un string, para que la entidad autor quede representada como objeto del dominio.
Revisá el criterio "Claridad del código y alineación con las instrucciones": La solución se lee como un buen ejemplo pedagógico de POO y responde a la consigna sin complejidad innecesaria. Está bien adaptada al formato inline. Mantené este estilo limpio y agregá pequeños comentarios solo si ayudan a entender la relación entre entidades.

"""

# 1. Define la clase Usuario con nombre y email
class Usuario:
    def __init__(self, nombre, email):
        # A: Inicializa los atributos
        self.nombre = nombre
        self.email = email

    def presentarse(self):
        # B: Devuelve un saludo que incluya el nombre
        return f"Hola: {self.nombre}"

# 2. Define la clase Post con titulo, contenido y autor
class Post:
    def __init__(self, titulo, contenido, autor):
        # A: Inicializa los atributos
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor

    def resumen(self):
        # B: Devuelve una frase con el titulo y el nombre del autor
        return f"El resumen es {self.titulo} y el autor es {self.autor}"

# 3. Crea una instancia de Usuario y una de Post, luego imprime sus métodos
usuario1 = Usuario("Andres", "andresl@email.com")
post1 = Post("Aprendiendo Python", "Hoy toca POO", "El profe")

# usuario_ejemplo = ...
print(usuario1.presentarse())

# post_ejemplo = ...
print(post1.resumen())