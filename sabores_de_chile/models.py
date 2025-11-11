from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nombre} - {self.precio} CLP"
