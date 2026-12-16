from django.shortcuts import render, redirect
from django import forms
from .models import Post

# TODO: Define la clase PostForm que herede de forms.ModelForm
# Debe usar el modelo Post y los campos ['titulo', 'contenido', 'autor', 'estado']

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'contenido', 'autor', 'estado']

def crear_post(request):
    if request.method == 'POST':
        # TODO: Crea una instancia de PostForm con los datos de request.POST
        form = PostForm(request.POST)
        
        # TODO: Si el formulario es válido, guárdalo y redirige a 'lista_posts'
        if form.is_valid():
            form.save()
            return redirect("lista_posts")
    else:
        # TODO: Crea una instancia del formulario vacío
        form = PostForm()
    
    return render(request, 'posts/post_form.html', {'form': form, 'titulo_pagina': 'Crear post', 'texto_boton': 'Crear'})