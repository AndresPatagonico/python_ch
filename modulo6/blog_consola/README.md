# Sistema de Gestión de Blog por Consola

Este proyecto es una aplicación interactiva por consola desarrollada en Python que permite gestionar publicaciones de un blog. Fue refactorizado para aplicar el paradigma de **Programación Orientada a Objetos (POO)** y **Persistencia de Datos en JSON**.

---

## Requisitos y Ejecución

- **Python 3.8+** instalado.

Para ejecutar la aplicación, abrir la terminal en la raíz del proyecto y correr:

```bash
python main.py


Estructura del Proyecto

blog_consola/
│
├── main.py              # Punto de entrada principal
├── README.md            # Documentación del proyecto
├── posts.json           # Base de datos local en formato JSON
│
└── blog/                # Paquete de la aplicación
    ├── __init__.py      # Identificador del paquete Python
    ├── datos.py         # Módulo de lectura y escritura de JSON
    ├── menu.py          # Interfaz de usuario interactiva por consola
    ├── modelos.py       # Definición de clases (Autor, Post, Blog)
    ├── operaciones.py   # Formateo y visualización de datos
    └── validaciones.py  # Control de entrada de usuario

Arquitectura Orientada a Objetos (POO)
El sistema modela el dominio del problema mediante tres clases principales definidas en blog/modelos.py:

# 1. Clase Autor
    Representa al creador de una publicación.

    * Atributos: nombre, bio.
    * Métodos:
        to_dict(): Serializa la instancia a un diccionario.
        from_dict(data): Deserializa un diccionario para instanciar la clase.

# 2. Clase Post
    Representa una publicación dentro del blog.

    * Atributos: id, titulo, contenido, autor, tags, estado.
    * Composición: El atributo autor contiene de forma obligatoria una instancia de la clase Autor.
    * Métodos:
        to_dict(): Convierte el post a diccionario, serializando también la instancia anidada de Autor.
        from_dict(data): Reconstruye la instancia de Post junto con el objeto Autor asociado.

# 3. Clase Blog
    Centraliza la colección de datos y la lógica de negocio del sistema.

    * Atributos: posts (lista de objetos Post).
    * Métodos:
    * obtener_posts(): Devuelve todas las publicaciones.
    * agregar_post(post): Agrega una nueva instancia de Post.
    * buscar_por_titulo(termino): Búsqueda insensible a mayúsculas/minúsculas.
    * filtrar_por_tag(tag): Filtrado por etiquetas exactas.
    * validar_posts(): Retorna publicaciones con información requerida completa.
    * to_list_of_dicts(): Prepara la lista completa para ser guardada en JSON.

# Persistencia de Datos (JSON)
    La gestión de persistencia se encuentra aislada en blog/datos.py mediante la librería nativa json:

    * 1. Lectura (cargar_posts): Al iniciar main.py, se lee posts.json. Cada objeto del arreglo JSON pasa por Post.from_dict(), reconstruyendo las instancias en memoria.
    * 2. Escritura (guardar_posts): Al seleccionar la opción de guardado o al salir del programa, se llama a blog.to_list_of_dicts(), convirtiendo las instancias a tipos nativos para escribirlos con json.dump().
    * 3. Manejo de Excepciones: Si posts.json no existe o está corrupto, la aplicación atrapa FileNotFoundError y json.JSONDecodeError, iniciando un blog vacío de forma segura.

# Cambios respecto a la entrega anterior
    * De Diccionarios a Clases: Se reemplazó el almacenamiento en diccionarios planos por objetos con métodos propios.
    * Composición de Clases: Los posts relacionan autores mediante objetos Autor en lugar de cadenas simples.
    * Persistencia Real: Los datos creados no se pierden al cerrar la consola; quedan almacenados en posts.json.
    * Lógica Centralizada: La manipulación de datos pasó a ser responsabilidad directa de la clase Blog.
