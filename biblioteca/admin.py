from django.contrib import admin
from .models import Autor, libro, Reseña

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nombre','nacionalidad']
    list_filter = ['nombre', 'nacionalidad']
    search_fields = ['nombre', 'nacionalidad']


@admin.register(libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ['titulo','autor','fecha_publicacion','resumen']
    list_filter = ['autor', 'fecha_publicacion']
    search_fields = ['titulo', 'autor']


@admin.register(Reseña)
class ReseñaAdmin(admin.ModelAdmin):
    list_display = ['libro','texto','calificacion','fecha']
    list_filter = ['libro', 'calificacion','fecha']
    search_fields = ['libro', 'calificacion']
