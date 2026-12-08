from django.db import models

# TODO: Crea la clase Post que herede de models.Model
# Debe tener:
# - titulo: un CharField de máximo 200 caracteres
# - contenido: un TextField
# - fecha_creacion: un DateTimeField que se asigne automáticamente al crear el post (auto_now_add=True)

class Post(models.Model):
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado"),
    ]

    # Implementa los campos aquí
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

# --- Instrucciones de Terminal (Simuladas en comentarios) ---
# 1. Generar la migración:
# python manage.py makemigrations

# 2. Aplicar la migración:
# python manage.py migrate