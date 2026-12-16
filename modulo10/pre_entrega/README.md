# Blog Django - Preentrega Módulo 10

Este proyecto es una aplicación web desarrollada con Django como parte del entrenamiento en desarrollo web. En esta entrega se implementa un sistema **CRUD completo** (Crear, Leer, Actualizar y Eliminar) para la gestión de publicaciones (`Post`) desde la interfaz del sitio, incorporando carga y visualización de imágenes mediante `ModelForm` y archivos `media`.

---

## Tecnologías y Herramientas

* Python 3.x
* Django 6.x
* SQLite3
* Pillow (procesamiento y validación de imágenes en `ImageField`)
* HTML5 & CSS3 (diseño responsive en modo oscuro)

---

## Estructura del Proyecto

```text
pre_entrega/
│
├── manage.py
├── README.md
├── requirements.txt
├── blog_project/
│   ├── settings.py
│   └── urls.py
├── media/
│   └── posts/
└── posts/
    ├── admin.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── acerca.html
    │       ├── lista_posts.html
    │       ├── detalle_post.html
    │       ├── post_form.html
    │       └── post_confirm_delete.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css


# Cómo ejecutar el proyecto localmente
# Clonar el repositorio:
git clone [https://github.com/AndresPatagonico/python_ch.git](https://github.com/AndresPatagonico/python_ch.git)

# Entrar a la carpeta de la entrega:
cd python_ch/modulo10/pre_entrega

# Crear y activar el entorno virtual:
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Instalar dependencias (incluye Django y Pillow):
pip install -r requirements.txt

# Aplicar migraciones a la base de datos:
python manage.py migrate

# Ejecutar el servidor de desarrollo:
python manage.py runserver


# Rutas principales disponibles
Inicio: http://127.0.0.1:8000/

Listado de Posts: http://127.0.0.1:8000/posts/

Crear Post: http://127.0.0.1:8000/posts/crear/

Detalle de Post: http://127.0.0.1:8000/posts/<id>/

Editar Post: http://127.0.0.1:8000/posts/<id>/editar/

Eliminar Post: http://127.0.0.1:8000/posts/<id>/eliminar/

Acerca de: http://127.0.0.1:8000/acerca/


# Funcionalidades CRUD Implementadas
Create (Crear): Formulario dinámico basado en PostForm(forms.ModelForm) para crear nuevas publicaciones con título, contenido, autor, estado e imagen opcional.

Read (Listar y Detalle): Listado general de publicaciones y vista individual de detalle con imagen destacada cuando está disponible.

Update (Editar): Edición de publicaciones existentes precargando los datos actuales (instance=post) y permitiendo reemplazar la imagen.

Delete (Eliminar): Eliminación segura con página de confirmación previa (post_confirm_delete.html).

Pruebas automatizadas: Suite de tests unitarios en posts/tests.py (python manage.py test) que valida rutas y operaciones CRUD.

# Configuración y Prueba de Manejo de Imágenes
Dependencia: Se instaló Pillow y se registró en requirements.txt.

Modelo (posts/models.py): Se agregó el campo opcional imagen = models.ImageField(upload_to='posts/', null=True, blank=True) al modelo Post.

Configuración (blog_project/settings.py): Se definieron MEDIA_URL = '/media/' y MEDIA_ROOT = BASE_DIR / 'media'.

Rutas en desarrollo (blog_project/urls.py): Se configuró static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) cuando DEBUG = True para servir las imágenes subidas en el navegador.

Formularios y Vistas: El formulario post_form.html incluye enctype="multipart/form-data" y las vistas crear_post y editar_post procesan request.FILES junto con request.POST.

# Cómo probar la carga de imágenes
Iniciar el servidor con python manage.py runserver.

Ingresar a http://127.0.0.1:8000/posts/crear/ (o hacer clic en + Nuevo Post en la barra de navegación).

Completar los campos del formulario, seleccionar un archivo de imagen desde Seleccionar archivo y presionar Publicar.

Verificar que la imagen se almacena en media/posts/ y se visualiza tanto en la vista de detalle como en el listado de publicaciones.

# Acceso al Panel de Administración
Crear un superusuario: python manage.py createsuperuser

Iniciar el servidor: python manage.py runserver

Ingresar desde el navegador a http://127.0.0.1:8000/admin/ con el usuario administrador creado para gestionar los posts.
