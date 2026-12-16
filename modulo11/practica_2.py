# Completa la configuración para habilitar el login, logout
# y la creación protegida de posts

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # TODO: Configurar la ruta para iniciar sesión usando LoginView
    # Pista: usar auth_views.LoginView.as_view()
    # La ruta debe llamarse 'login'
    path('login/', auth_views.LoginView.as_view(), name='login'),
    # TODO: Configurar la ruta para cerrar sesión usando LogoutView
    # Pista: usar auth_views.LogoutView.as_view()
    # La ruta debe llamarse 'logout'
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

# En posts/views.py

from django.contrib.auth.decorators import login_required

# TODO: Importar render y redirect desde django.shortcuts
from django.shortcuts import render, redirect
# TODO: Importar PostForm desde forms.py
from .forms import PostForm
# TODO: Proteger esta vista con login_required
def crear_post(request):
    # TODO: Si el usuario envía el formulario con método POST:
    # - crear el formulario con request.POST y request.FILES
    # - verificar si es válido
    # - guardar el post
    # - asignar request.user como autor
    # - redirigir a la lista de posts
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            return redirect('lista_posts')
    # TODO: Si el usuario entra por GET:
    # - crear un formulario vacío
    else:
        form = PostForm()
    # TODO: Mostrar el template 'posts/post_form.html'
    # enviando el formulario en el contexto
    return render(request, 'posts/post_form.html', {'form': form})