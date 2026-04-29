import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')
django.setup()

from biblioteca.models import Autor, Libro

Autor.objects.all().delete()

autor1 = Autor.objects.create(
    nombre="Gabriel García Márquez",
    nacionalidad="Colombiana"
)

autor2 = Autor.objects.create(
    nombre="George Orwell",
    nacionalidad="Británica"
)

Libro.objects.create(
    titulo="Cien años de soledad",
    autor=autor1,
    fecha_publicacion="1967-05-30",
    resumen="Realismo mágico"
)

Libro.objects.create(
    titulo="1984",
    autor=autor2,
    fecha_publicacion="1949-06-08",
    resumen="Distopía"
)

print("✔ Datos creados correctamente")