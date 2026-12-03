from django.urls import path
from . import views


"""
3 - posts/urls.py (El menú local de la app)
Es el mapa de rutas de la aplicación. Relaciona las direcciones web que escribe el usuario con las 
funciones de views.py. 
Por ejemplo, dice: "si alguien entra a /contacto/, ejecutá la función contacto de views.py".

"""

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("posts/", views.lista_posts, name="lista_posts"),
    path("contacto/", views.contacto, name="contacto"),
]