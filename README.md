Proyecto Django con modelos Autor, Libro y Reseña.
Incluye panel de administración y script de carga inicial de datos.

## Instalación

1. Clonar el repositorio:
git clone <url-del-repo>

2. Crear entorno virtual:
python -m venv env

3. Activar entorno:
- Windows: env\Scripts\activate
- Linux/Mac: source env/bin/activate

4. Instalar dependencias:
pip install -Django

5. Migraciones:
python manage.py migrate

6. Crear superusuario:
python manage.py createsuperuser

7. Ejecutar servidor:
python manage.py runserver

## Para cargar datos Iniciales:

python manage.py shell
>>> exec(open('pobar_datos.py').read())

## Markdown

- CRUD completo desde admin
- Relación Autor → Libros
- Relación Libro → Reseñas
- Script de carga inicial