from django.contrib import admin
from .models import Post


admin.site.site_header = "Administración de Mi Blog"
admin.site.site_title = "Panel del Blog"
admin.site.index_title = "Gestión de contenidos"


# “Registra el modelo Post usando esta configuración de administración”
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # La propiedad list_display define qué columnas queremos ver en la tabla principal del admin.
    list_display = ("titulo", "autor", "fecha_creacion", "estado")
    # La propiedad search_fields agrega una barra de búsqueda.
    search_fields = ("titulo", "contenido", "autor")
    # La propiedad list_filter agrega filtros laterales.
    list_filter = ("estado", "fecha_creacion")
    list_editable = ("estado",)
