from django.shortcuts import render
from .models import Post

def lista_posts(request):
    # Obtener todos los registros de la tabla Post mediante el ORM
    posts = Post.objects.all()
    
    # Construir el contexto asignando 'posts' a la clave 'posts_list'
    context = {
        'posts_list': posts,
    }
    
    # Enviar los datos al template 'blog/lista_posts.html'
    return render(request, 'blog/lista_posts.html', context)
