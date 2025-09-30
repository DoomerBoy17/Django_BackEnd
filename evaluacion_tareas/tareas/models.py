from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# Create your models here.

class Tarea(models.Model):
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    prioridad = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(3)])
    vigente = models.BooleanField(default=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_limite = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.titulo