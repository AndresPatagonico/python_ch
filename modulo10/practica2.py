from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import PostForm

def editar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    
    if request.method == "POST":
        # TODO: Crear el formulario con request.POST e instance=post
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save()
            return redirect('detalle_post', slug=post.slug)
    else:
        # TODO: Crear el formulario vacío pero vinculado a la instancia del post
        form = PostForm(instance=post)
    
    return render(request, 'posts/post_form.html', {'form': form, 'post': post, 'titulo_pagina': 'Editar post', 'texto_boton': 'Guardar cambios'})

def eliminar_post(request, slug):
    # TODO: Obtener el post
    post = get_object_or_404(Post, slug=slug)
    
    # TODO: Si el método es POST, borrar el post y redirigir a 'lista_posts'
    if request.method == "POST":
        post.delete()
        return redirect('lista_posts')

    # Si es GET, renderizamos la plantilla de confirmación
    return render(request, 'posts/post_confirm_delete.html', {'post': post})