# paneladmin/models.py
from django.db import models

# Categorías posibles para los productos que se venden
CATEGORIAS = [
    ('Shampoo', 'Shampoo'),
    ('Mascarilla', 'Mascarilla'),
    ('Serum', 'Serum'),
    ('Spray', 'Spray'),
]

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, default='Sin descripción')
    categoria = models.CharField(
        max_length=50,
        choices=CATEGORIAS,
        blank=True,
        null=True
    )
    stock = models.IntegerField(default=0)
    precio = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    se_vende = models.BooleanField(default=False)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)

    def __str__(self):
        return self.nombre
