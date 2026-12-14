from django.db import models

# Create your models here.
class usuario(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return self.nombre

class categoriaServicio(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    activa = models.BooleanField(default=True)
    def __str__(self):
        return self.nombre

class vehiculo(models.Model):
    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.IntegerField()
    propietario = models.ForeignKey(usuario, on_delete=models.CASCADE)

    def __str__(self):
        return self.patente

class ordenTrabajo (models.Model):
    folio = models.CharField(max_length=20, unique=True)
    vehiculo = models.ForeignKey(vehiculo, on_delete=models.CASCADE)
    categoria = models.ForeignKey(categoriaServicio, on_delete=models.CASCADE)
    diagnostico = models.TextField()
    costo_total = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
