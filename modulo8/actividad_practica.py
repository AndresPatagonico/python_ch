# posts/views.py
from django.shortcuts import render

# TODO: Crea la vista 'inicio' que renderice 'posts/inicio.html'
def inicio(request):
    return render(request, "posts/inicio.html")

# TODO: Crea la vista 'lista_posts' que renderice 'posts/lista_posts.html'
def lista_posts(request):
    return render(request, "posts/lista_posts.html")

# TODO: Crea la vista 'detalle_post' que reciba 'post_id' y renderice 'posts/detalle_post.html'
def detalle_post(request, post_id):
    post = {
        "id": post_id,
        "titulo": f"Post número {post_id}",
        "contenido": "Este es el contenido de ejemplo del post.",
        "autor": "Ana",
    }

    return render(request, "posts/detalle_post.html", {"post": post})

# posts/urls.py (Configuración de rutas)
from django.urls import path

# TODO: Importa las vistas desde el archivo actual (.)
from . import views

urlpatterns = [
    # TODO: Define la ruta para la portada (path vacío)
    path("", views.inicio, name="inicio"),
    # TODO: Define la ruta para 'posts/'
    path("posts/", views.lista_posts, name="lista_posts"),
    # TODO: Define la ruta dinámica para 'post/<int:post_id>/'
    path("post/<int:post_id>/", views.detalle_post, name="detalle_post"),
]