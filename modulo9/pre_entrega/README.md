# Blog Django - Preentrega Módulo 8

Este proyecto es una aplicación web desarrollada con Django como parte del entrenamiento en desarrollo web. En esta entrega se implementa la arquitectura base del sitio utilizando vistas basadas en funciones (FBVs), herencia de plantillas HTML y archivos estáticos estilizados con CSS personalizado en modo oscuro.

---

## 🛠️ Tecnologías y Herramientas

* Python 3.x
* Django 5.x / 6.x
* HTML5 & CSS3

---

## 📁 Estructura del Proyecto

```text
pre_entrega/
│
├── manage.py
├── README.md
├── requirements.txt
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── posts/
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       └── acerca.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css

### Cómo ejecutar el proyecto localmente
# Clonar el repositorio:
git clone [https://github.com/AndresPatagonico/python_ch.git](https://github.com/AndresPatagonico/python_ch.git)

# Entrar a la carpeta de la entrega:
cd python_ch/modulo8/pre_entrega

# Crear y activar el entorno virtual:
python -m venv venv
.\venv\Scripts\Activate.ps1

# Instalar dependencias:
pip install -r requirements.txt

# Ejecutar el servidor de desarrollo:
python manage.py runserver

# Acceder desde el navegador:
Inicio: http://127.0.0.1:8000/
Acerca de: http://127.0.0.1:8000/acerca/

# Funcionalidades implementadas
Layout base con menú de navegación reutilizable (base.html).
Herencia de plantillas ({% extends %} y {% block content %}).
Carga de archivos estáticos ({% load static %}).
Estilizado responsive con paleta de colores en modo oscuro (estilos.css).


## Acceso al Panel de Administración
1. Aplicar migraciones: `python manage.py migrate`
2. Crear un superusuario: `python manage.py createsuperuser`
3. Iniciar el servidor: `python manage.py runserver`
4. Ingresar desde el navegador a `http://127.0.0.1:8000/admin/` con el usuario administrador creado para gestionar los posts.

