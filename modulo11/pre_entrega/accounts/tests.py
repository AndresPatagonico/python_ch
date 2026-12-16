from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Perfil


class AccountsTests(TestCase):
    def test_registro_crea_usuario_y_perfil(self):
        response = self.client.post(
            reverse("registro"),
            {
                "username": "nuevo_usuario",
                "email": "nuevo@example.com",
                "first_name": "Martin",
                "last_name": "Lovos",
                "password1": "ClaveSuperSegura2026!",
                "password2": "ClaveSuperSegura2026!",
            },
        )
        self.assertEqual(response.status_code, 302)
        usuario = User.objects.get(username="nuevo_usuario")
        self.assertTrue(Perfil.objects.filter(user=usuario).exists())

    def test_perfil_requiere_login(self):
        response = self.client.get(reverse("perfil"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_editar_perfil_autenticado(self):
        user = User.objects.create_user(
            username="editor",
            email="editor@example.com",
            password="ClaveSuperSegura2026!",
        )
        Perfil.objects.create(user=user)
        self.client.login(username="editor", password="ClaveSuperSegura2026!")

        response = self.client.post(
            reverse("editar_perfil"),
            {
                "first_name": "Andres",
                "last_name": "Proto",
                "email": "editor@example.com",
                "biografia": "Desarrollador Python y Django",
                "link_web": "https://github.com/AndresPatagonico",
            },
        )
        self.assertEqual(response.status_code, 302)
        user.perfil.refresh_from_db()
        self.assertEqual(user.perfil.biografia, "Desarrollador Python y Django")
