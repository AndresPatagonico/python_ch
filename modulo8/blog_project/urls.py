"""
URL configuration for blog_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import path, include

"""
4 - blog_project/urls.py (La recepción del edificio)

Es el ruteador principal de todo el sitio. Cuando entra una petición web, Django mira primero este archivo. 
Al agregar path('', include('posts.urls')), le estás diciendo al proyecto principal: "cualquier ruta que 
llegue, delegala y buscá si coincide en el mapa de posts.urls".
"""

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('posts.urls')),
]
