from django.db import models


class InfoRestaurante(models.Model):
    nombre_fantasia = models.CharField(max_length=120)
    direccion = models.CharField(max_length=200)
    telefono_reservas = models.CharField(max_length=30)
    horario_atencion = models.CharField(max_length=120)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    abierto_ahora = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Información del restaurante'
        verbose_name_plural = 'Información del restaurante'

    def __str__(self):
        return self.nombre_fantasia


class CategoriaMenu(models.Model):
    nombre = models.CharField(max_length=80)
    icono = models.CharField(max_length=10, blank=True)
    orden = models.PositiveIntegerField(default=0)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ['orden', 'id']
        verbose_name = 'Categoría del menú'
        verbose_name_plural = 'Categorías del menú'

    def __str__(self):
        return self.nombre


class Plato(models.Model):
    codigo = models.CharField(max_length=30, unique=True)
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to='platos/', blank=True, null=True)
    disponible = models.BooleanField(default=True)
    es_vegano = models.BooleanField(default=False)
    categoria = models.ForeignKey(
        CategoriaMenu,
        on_delete=models.CASCADE,
        related_name='platos',
    )

    class Meta:
        ordering = ['categoria__orden', 'id']

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'
