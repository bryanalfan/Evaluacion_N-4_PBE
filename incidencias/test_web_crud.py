from django.test import TestCase
from django.urls import reverse

from .models import (
    Categoria,
    Destino,
    PaqueteTuristico,
    Reserva,
    Resena,
    Viajero,
)


class CrudWebTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.categoria = Categoria.objects.create(nombre="Naturaleza web")
        cls.destino = Destino.objects.create(
            nombre="Parque de prueba",
            ciudad="Coyhaique",
            pais="Chile",
            descripcion="Destino para las pruebas del CRUD web.",
        )
        cls.viajero = Viajero.objects.create(
            nombre="Viajero de prueba",
            correo="viajero.web@ejemplo.cl",
        )
        cls.paquete = PaqueteTuristico.objects.create(
            nombre="Paquete de prueba",
            descripcion="Paquete para las pruebas del CRUD web.",
            destino=cls.destino,
            categoria=cls.categoria,
            precio="100000.00",
            duracion_dias=3,
            max_personas=4,
        )

    def test_navegacion_publica_y_listas_de_todas_las_entidades(self):
        respuesta = self.client.get(reverse("bienvenida"))
        self.assertEqual(respuesta.status_code, 200)
        for recurso in (
            "categorias",
            "destinos",
            "viajeros",
            "paquetes",
            "reservas",
            "resenas",
        ):
            with self.subTest(recurso=recurso):
                respuesta = self.client.get(reverse(f"web:{recurso}-lista"))
                self.assertEqual(respuesta.status_code, 200)

    def test_crud_web_completo_para_las_seis_entidades(self):
        casos = [
            (
                "categorias",
                {
                    "nombre": "Ecoturismo web",
                    "descripcion": "Experiencias responsables",
                    "habilitado": "on",
                },
                {"descripcion": "Turismo responsable"},
            ),
            (
                "destinos",
                {
                    "nombre": "Lago de prueba",
                    "ciudad": "Puerto Varas",
                    "pais": "Chile",
                    "descripcion": "Un destino de prueba.",
                    "mejor_epoca": "Verano",
                    "habilitado": "on",
                },
                {"mejor_epoca": "Todo el año"},
            ),
            (
                "viajeros",
                {
                    "nombre": "Ana Prueba",
                    "correo": "ana.web@ejemplo.cl",
                    "telefono": "+56955555555",
                    "nacionalidad": "Chilena",
                },
                {"telefono": "+56966666666"},
            ),
            (
                "paquetes",
                {
                    "nombre": "Aventura de prueba",
                    "descripcion": "Recorrido de prueba.",
                    "destino": self.destino.pk,
                    "categoria": self.categoria.pk,
                    "precio": "120000.00",
                    "duracion_dias": "4",
                    "max_personas": "5",
                    "habilitado": "on",
                },
                {"precio": "130000.00"},
            ),
            (
                "reservas",
                {
                    "viajero": self.viajero.pk,
                    "paquete": self.paquete.pk,
                    "fecha_inicio": "2027-10-12",
                    "cantidad_personas": "2",
                    "estado": "pendiente",
                },
                {"estado": "confirmada"},
            ),
            (
                "resenas",
                {
                    "destino": self.destino.pk,
                    "viajero": self.viajero.pk,
                    "puntuacion": "5",
                    "comentario": "Una experiencia excelente.",
                },
                {"comentario": "Una experiencia inolvidable."},
            ),
        ]
        creados = {}

        for recurso, datos, cambios in casos:
            with self.subTest(recurso=recurso):
                respuesta = self.client.post(
                    reverse(f"web:{recurso}-crear"), datos
                )
                self.assertEqual(respuesta.status_code, 302, respuesta.content.decode())
                objeto = {
                    "categorias": Categoria,
                    "destinos": Destino,
                    "viajeros": Viajero,
                    "paquetes": PaqueteTuristico,
                    "reservas": Reserva,
                    "resenas": Resena,
                }[recurso].objects.latest("pk")
                creados[recurso] = objeto

                detalle_url = reverse(
                    f"web:{recurso}-detalle", kwargs={"pk": objeto.pk}
                )
                self.assertEqual(self.client.get(detalle_url).status_code, 200)
                self.assertEqual(
                    self.client.get(reverse(f"web:{recurso}-lista")).status_code,
                    200,
                )

                datos_actualizados = {**datos, **cambios}
                respuesta = self.client.post(
                    reverse(
                        f"web:{recurso}-editar", kwargs={"pk": objeto.pk}
                    ),
                    datos_actualizados,
                )
                self.assertEqual(
                    respuesta.status_code, 302, respuesta.content.decode()
                )

                respuesta = self.client.get(
                    reverse(
                        f"web:{recurso}-eliminar", kwargs={"pk": objeto.pk}
                    )
                )
                self.assertEqual(respuesta.status_code, 200)
                self.assertTemplateUsed(
                    respuesta, "incidencias/confirmar_eliminacion.html"
                )

        orden_eliminacion = (
            "reservas",
            "resenas",
            "paquetes",
            "viajeros",
            "destinos",
            "categorias",
        )
        for recurso in orden_eliminacion:
            objeto = creados[recurso]
            respuesta = self.client.post(
                reverse(
                    f"web:{recurso}-eliminar", kwargs={"pk": objeto.pk}
                )
            )
            self.assertEqual(respuesta.status_code, 302)
            self.assertFalse(type(objeto).objects.filter(pk=objeto.pk).exists())

    def test_formulario_reserva_rechaza_exceder_capacidad(self):
        respuesta = self.client.post(
            reverse("web:reservas-crear"),
            {
                "viajero": self.viajero.pk,
                "paquete": self.paquete.pk,
                "fecha_inicio": "2027-10-12",
                "cantidad_personas": "5",
                "estado": "pendiente",
            },
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "admite hasta 4 personas")
        self.assertEqual(Reserva.objects.count(), 0)

    def test_no_permite_eliminar_registro_con_dependencias(self):
        respuesta = self.client.post(
            reverse("web:categorias-eliminar", kwargs={"pk": self.categoria.pk})
        )
        self.assertEqual(respuesta.status_code, 302)
        self.assertTrue(Categoria.objects.filter(pk=self.categoria.pk).exists())
        respuesta = self.client.get(reverse("web:categorias-lista"))
        self.assertContains(respuesta, "tiene otros registros asociados")
