from django.contrib import admin

from .models import CategoriaMenu, InfoRestaurante, Plato


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = ('nombre_fantasia', 'horario_atencion', 'abierto_ahora')


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'icono', 'orden', 'activa')
    list_editable = ('orden', 'activa')


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'categoria', 'precio', 'disponible', 'es_vegano','imagen')
    list_filter = ('categoria', 'disponible', 'es_vegano')
    search_fields = ('codigo', 'nombre')
