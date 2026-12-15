from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoriaMenuViewSet, PlatoViewSet, RestauranteView

router = DefaultRouter()
router.register('categorias', CategoriaMenuViewSet, basename='categoria')
router.register('platos', PlatoViewSet, basename='plato')

urlpatterns = [
    path('restaurante/', RestauranteView.as_view(), name='restaurante'),
    path('', include(router.urls)),
]
