from django.test import TestCase
from django.urls import reverse
from .models import Post


class BlogCRUDTests(TestCase):
    def setUp(self):
        self.post = Post.objects.create(
            titulo="Post de Prueba",
            contenido="Contenido inicial",
            autor="Andres",
            estado="publicado",
        )

    def test_rutas_principales_responden_200(self):
        rutas = [
            reverse("inicio"),
            reverse("acerca"),
            reverse("lista_posts"),
            reverse("crear_post"),
            reverse("detalle_post", args=[self.post.pk]),
            reverse("editar_post", args=[self.post.pk]),
            reverse("eliminar_post", args=[self.post.pk]),
        ]
        for url in rutas:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)

    def test_crear_post(self):
        response = self.client.post(
            reverse("crear_post"),
            {
                "titulo": "Nuevo Post CRUD",
                "contenido": "Texto creado desde test",
                "autor": "Andres",
                "estado": "publicado",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Post.objects.filter(titulo="Nuevo Post CRUD").exists())

    def test_editar_post(self):
        response = self.client.post(
            reverse("editar_post", args=[self.post.pk]),
            {
                "titulo": "Post Editado",
                "contenido": "Contenido actualizado",
                "autor": "Andres",
                "estado": "publicado",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.titulo, "Post Editado")

    def test_eliminar_post(self):
        response = self.client.post(reverse("eliminar_post", args=[self.post.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
        

