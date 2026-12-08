from django.shortcuts import render

def lista_posts(request):
    posts = [
        {"id": 1, "titulo": "Mi primer post", "autor": "Ana"},
        {"id": 2, "titulo": "Aprendiendo Django", "autor": "Luis"},
        {"id": 3, "titulo": "Rutas y vistas", "autor": "Marta"},
    ]

    return render(request, "posts/lista_posts.html", {"posts": posts})


def detalle_post(request, post_id):
    post = {
        "id": post_id,
        "titulo": f"Post número {post_id}",
        "contenido": "Este es el contenido de ejemplo del post.",
        "autor": "Ana",
    }

    return render(request, "posts/detalle_post.html", {"post": post})

# Actividad practica.
def acerca_de(request):
    return render(request,"posts/acerca_de.html")