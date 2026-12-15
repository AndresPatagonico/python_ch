from django.test import TestCase
from django.urls import reverse
from .models import Post


class BlogTests(TestCase):
    def setUp(self):
        # Creamos datos de prueba en una base de datos temporal
        self.post_publicado = Post.objects.create(
            titulo="Post Visible",
            contenido="Contenido público de prueba",
            autor="Andres",
            estado="publicado",
        )
        self.post_borrador = Post.objects.create(
            titulo="Post Oculto",
            contenido="Contenido en borrador",
            autor="Andres",
            estado="borrador",
        )

    def test_rutas_responden_200(self):
        # Valida las rutas del Módulo 8 y la nueva ruta de posts del Módulo 9
        rutas = ["inicio", "acerca", "lista_posts"]
        for nombre_ruta in rutas:
            response = self.client.get(reverse(nombre_ruta))
            self.assertEqual(response.status_code, 200)

    def test_solo_muestra_posts_publicados(self):
        # Valida que el ORM filtre correctamente en /posts/
        response = self.client.get(reverse("lista_posts"))
        self.assertContains(response, "Post Visible")
        self.assertNotContains(response, "Post Oculto")


