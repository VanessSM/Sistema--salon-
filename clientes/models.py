from django.db import models

# -------------------- CITA (Modal de Index) --------------------
class Cita(models.Model):
    servicio = models.CharField(max_length=100)
    nombre_cliente = models.CharField(max_length=100)
    telefono_cliente = models.CharField(max_length=20)
    email_cliente = models.EmailField()
    fecha = models.DateField()
    hora = models.TimeField()

    def __str__(self):
        return f"{self.nombre_cliente} - {self.servicio} ({self.fecha} {self.hora})"


# -------------------- CITA ADMIN (Panel Administrador) --------------------
class CitaAdmin(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    ]

    servicio = models.CharField(max_length=200)
    nombre_cliente = models.CharField(max_length=200)
    telefono_cliente = models.CharField(max_length=20)
    email_cliente = models.EmailField()
    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    leido_admin = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre_cliente} - {self.servicio} ({self.fecha} {self.hora})"


# -------------------- PRODUCTOS --------------------
class Producto(models.Model):
    categoria = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='productos/')  # o usa URL si vienen externas
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.categoria})"
