from django.http import HttpResponse

"""
2 - posts/views.py (La cocina / Las Vistas).
Acá vive la lógica. Cada función (inicio, lista_posts, contacto) recibe la petición de la web 
(request) y prepara la respuesta. Por ahora devuelve un texto simple en pantalla usando HttpResponse, 
pero más adelante acá vas a buscar datos de la base de datos o renderizar pantallas completas.
"""

def inicio(request):
    return HttpResponse("Bienvenido a mi blog")

def lista_posts(request):
    return HttpResponse("Estos son los posts del blog")

def contacto(request):
    return HttpResponse("Página de contacto")