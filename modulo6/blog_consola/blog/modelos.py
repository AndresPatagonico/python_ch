class Autor:
    def __init__(self, nombre, bio, especialidad="General", redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales if redes_sociales is not None else []

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def from_dict(cls, data):
        if not data or not isinstance(data, dict):
            return cls("Anónimo", "Sin biografía")
        return cls(
            nombre=data.get("nombre", "Anónimo"),
            bio=data.get("bio", "Sin biografía"),
            especialidad=data.get("especialidad", "General"),
            redes_sociales=data.get("redes_sociales", [])
        )


class Post:
    def __init__(self, id, titulo, contenido, autor, tags=None, estado="borrador"):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        
        # Composición: autor debe ser una instancia de la clase Autor
        if isinstance(autor, dict):
            self.autor = Autor.from_dict(autor)
        elif isinstance(autor, Autor):
            self.autor = autor
        else:
            self.autor = Autor(str(autor), "Sin biografía")
            
        self.tags = list(tags) if tags is not None else []
        self.estado = estado

    def to_dict(self):
        """Convierte la instancia de Post a un diccionario serializable."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.to_dict() if isinstance(self.autor, Autor) else self.autor,
            "tags": self.tags,
            "estado": self.estado
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye un objeto Post a partir de un diccionario cargado desde JSON."""
        if not isinstance(data, dict):
            return None
            
        autor_data = data.get("autor", {})
        autor_obj = Autor.from_dict(autor_data)
        
        return cls(
            id=data.get("id"),
            titulo=data.get("titulo", ""),
            contenido=data.get("contenido", ""),
            autor=autor_obj,
            tags=data.get("tags", []),
            estado=data.get("estado", "borrador")
        )


class Blog:
    def __init__(self, posts=None):
        self.posts = posts if posts is not None else []

    def obtener_posts(self):
        return self.posts

    def agregar_post(self, post):
        self.posts.append(post)

    def buscar_por_titulo(self, termino):
        termino_lower = termino.strip().lower()
        return [
            post for post in self.posts 
            if termino_lower in post.titulo.lower()
        ]

    def filtrar_por_tag(self, tag):
        tag_lower = tag.strip().lower()
        return [
            post for post in self.posts 
            if any(tag_lower == t.lower() for t in post.tags)
        ]

    def validar_posts(self):
        posts_validos = []
        for post in self.posts:
            nombre_autor = post.autor.nombre if isinstance(post.autor, Autor) else str(post.autor)
            if post.titulo.strip() and post.contenido.strip() and nombre_autor.strip():
                posts_validos.append(post)
        return posts_validos

    """Convierte todas las instancias de Post a una lista de diccionarios para escribir el JSON."""
    def to_list_of_dicts(self):
        return [post.to_dict() for post in self.posts]