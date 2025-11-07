from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    contraseña = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    es_admin = models.BooleanField(default=False) #####

    def __str__(self):
        return f"Usuario: {self.nombre} {self.apellido} - Email: {self.email}"






