from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Post


class BlogCRUDAuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            email="tester@example.com",
            password="PasswordSegura123!",
        )
        self.post = Post.objects.create(
            titulo="Post de Prueba",
            contenido="Contenido inicial",
            autor="tester",
            estado="publicado",
        )

    def test_rutas_publicas_responden_200(self):
        rutas_publicas = [
            reverse("inicio"),
            reverse("acerca"),
            reverse("lista_posts"),
            reverse("detalle_post", args=[self.post.pk]),
        ]
        for url in rutas_publicas:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)

    def test_rutas_protegidas_redirigen_a_login_si_anonimo(self):
        rutas_protegidas = [
            reverse("crear_post"),
            reverse("editar_post", args=[self.post.pk]),
            reverse("eliminar_post", args=[self.post.pk]),
        ]
        for url in rutas_protegidas:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response.url)

    def test_crear_editar_eliminar_post_autenticado(self):
        self.client.login(username="tester", password="PasswordSegura123!")

        # Crear
        resp_create = self.client.post(
            reverse("crear_post"),
            {
                "titulo": "Nuevo Post Auth",
                "contenido": "Texto creado autenticado",
                "autor": "tester",
                "estado": "publicado",
            },
        )
        self.assertEqual(resp_create.status_code, 302)
        nuevo_post = Post.objects.get(titulo="Nuevo Post Auth")

        # Editar
        resp_edit = self.client.post(
            reverse("editar_post", args=[nuevo_post.pk]),
            {
                "titulo": "Post Editado Auth",
                "contenido": "Texto modificado",
                "autor": "tester",
                "estado": "archivado",
            },
        )
        self.assertEqual(resp_edit.status_code, 302)
        nuevo_post.refresh_from_db()
        self.assertEqual(nuevo_post.titulo, "Post Editado Auth")
        self.assertEqual(nuevo_post.estado, "archivado")

        # Eliminar
        resp_delete = self.client.post(reverse("eliminar_post", args=[nuevo_post.pk]))
        self.assertEqual(resp_delete.status_code, 302)
        self.assertFalse(Post.objects.filter(pk=nuevo_post.pk).exists())
        
