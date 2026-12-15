from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CategoriaMenu, InfoRestaurante, Plato
from .serializers import (
    CategoriaMenuSerializer,
    InfoRestauranteSerializer,
    PlatoSerializer,
)


class RestauranteView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        info = InfoRestaurante.objects.first()
        if info is None:
            return Response(
                {'detail': 'Información del restaurante no configurada.'},
                status=404,
            )
        serializer = InfoRestauranteSerializer(info, context={'request': request})
        return Response(serializer.data)


class CategoriaMenuViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True).order_by('orden', 'id')
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.select_related('categoria').all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
