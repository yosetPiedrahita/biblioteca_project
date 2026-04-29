## Objetivo del entregable

El objetivo de esta  fue construir una aplicación base en Django enfocada en el uso del ORM y el panel de administración, permitiendo gestionar autores, libros y reseñas.

En esta etapa no se desarrollaron vistas públicas, ya que el enfoque principal está en la administración de datos desde Django Admin.

## Diseño del sistema

Se definieron tres modelos principales dentro de la aplicación biblioteca:

Autor
Libro
Reseña


## Relaciones entre modelos

Se implementaron las siguientes relaciones:

Un Autor puede tener múltiples Libros (One-to-Many).
Un Libro puede tener múltiples Reseñas (One-to-Many).

Estas relaciones se modelaron utilizando ForeignKey en Django,  pero aun no el modelo Maany-to-Many

## Uso del ORM de Django

El ORM fue utilizado para:

Crear y relacionar objetos entre modelos.
Consultar datos desde la shell de Django.
Automatizar la carga de información mediante scripts.

Ejemplo de acceso inverso gracias a related_name:

autor.libros.all()

Esto permite obtener todos los libros asociados a un autor de forma clara y eficiente.

Se implementaron validaciones para asegurar la calidad de los datos:

Autor: el nombre no puede estar vacío ni contener solo espacios.
Libro: el resumen debe tener una longitud mínima.
Reseña: la calificación debe estar dentro de un rango válido.

Estas validaciones se implementaron mediante validadores personalizados y permiten prevenir errores antes de guardar en la base de datos.

## Panel de administración

Se registraron los modelos en admin.py, permitiendo realizar un CRUD completo:

Crear, editar y eliminar autores, libros y reseñas.
Visualizar relaciones entre entidades.
Navegar entre objetos relacionados.

Opcionalmente, se personalizó la visualización usando:

list_display
search_fields


## Script de carga de datos

Se desarrolló un script (probar_datos.py) para poblar la base de datos automáticamente.

Características:

Uso de django.setup() para inicializar el entorno.
Creación de autores, libros y reseñas relacionadas.
Ejecución desde la shell de Django.

Ejemplo de ejecución:

python manage.py shell
>>> exec(open('probar_datos.py').read())
##Estructura del proyecto
Proyecto: biblioteca_project
Aplicación: biblioteca

Se respetó la estructura estándar de Django, separando correctamente configuración, modelos, vistas y administración.

