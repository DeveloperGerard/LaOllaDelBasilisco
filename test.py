import os
import sys

import django


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.test import TestCase

from carta.models import CategoriaMenu, InfoRestaurante, Plato


class ProyectoBasicoTest(TestCase):
    def test_api_basica(self):
        restaurante = InfoRestaurante.objects.create(
            nombre_fantasia="La Olla del Basilisco",
            direccion="Calle Principal 123",
            telefono_reservas="+56 9 1234 5678",
            horario_atencion="12:00 - 23:00",
        )
        categoria = CategoriaMenu.objects.create(nombre="Entradas", orden=1)
        Plato.objects.create(
            codigo="ENT-001",
            nombre="Plato de prueba",
            descripcion="Verifica que la API funcione",
            precio="9.99",
            categoria=categoria,
        )

        respuestas = [
            self.client.get("/api/restaurante/", HTTP_HOST="127.0.0.1"),
            self.client.get("/api/categorias/", HTTP_HOST="127.0.0.1"),
            self.client.get("/api/platos/", HTTP_HOST="127.0.0.1"),
        ]

        for respuesta in respuestas:
            self.assertEqual(respuesta.status_code, 200)

        self.assertEqual(respuestas[0].json()["nombre_fantasia"], restaurante.nombre_fantasia)
        self.assertEqual(respuestas[1].json()[0]["nombre"], categoria.nombre)
        self.assertEqual(respuestas[2].json()[0]["nombre"], "Plato de prueba")


if __name__ == "__main__":
    from django.test.runner import DiscoverRunner

    resultado = DiscoverRunner(verbosity=2).run_tests(["test"])
    sys.exit(bool(resultado))
