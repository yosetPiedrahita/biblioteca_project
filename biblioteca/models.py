from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

#validadores
def validar_Nombre(value):
    if not value.strip():
        raise ValidationError("no se admite campos vacios")

def validar_Resumen(value):
        if len(value) < 20:
            raise ValidationError("Resumen muy corto")
        if len(value) >150:
            raise ValidationError("demasiado largo")


class Autor(models.Model):
    nombre = models.CharField(max_length=100, verbose_name='Nombre', validators=[validar_Nombre])
    nacionalidad = models.CharField(max_length=100, verbose_name='Nacionalidad')

    class Meta:
        ordering =['nombre']
        verbose_name = 'Autore'

    def __str__(self):
        return self.nombre


class libro(models.Model):
    titulo = models.CharField(max_length=100, verbose_name='Titulo')
    autor = models.ForeignKey(Autor , on_delete=models.CASCADE, related_name='libros')
    fecha_publicacion = models.DateField(verbose_name='Fecha publicacion')
    resumen = models.TextField(verbose_name='Resumen',validators=[validar_Resumen])

    def __str__(self):
        return self.titulo
    
    
class Reseña(models.Model):
    libro = models.ForeignKey(libro,on_delete=models.CASCADE, related_name='Reseñas' )
    texto = models.TextField(verbose_name='Descripcion')
    calificacion = models.IntegerField(verbose_name='Calificacion',validators=[MinValueValidator(1),MaxValueValidator(5)])
    fecha = models.DateField(verbose_name='fecha')

    def __str__(self):
        return f"{self.libro} : {self.calificacion}/5"
    
        