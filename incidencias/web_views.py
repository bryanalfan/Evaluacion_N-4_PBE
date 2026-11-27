from django.contrib import messages
from django.db.models import ProtectedError
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import (
    CategoriaForm,
    DestinoForm,
    PaqueteTuristicoForm,
    ReservaForm,
    ResenaForm,
    ViajeroForm,
)
from .models import Categoria, Destino, PaqueteTuristico, Reserva, Resena, Viajero


class FilasDeCamposMixin:
    campos_mostrar = ()

    def valor_campo(self, objeto, campo):
        metodo_display = getattr(objeto, f"get_{campo}_display", None)
        if metodo_display:
            return metodo_display()
        return getattr(objeto, campo)

    def filas(self, objeto):
        return [
            (objeto._meta.get_field(campo).verbose_name, self.valor_campo(objeto, campo))
            for campo in self.campos_mostrar
        ]


class ListaEntidadView(FilasDeCamposMixin, ListView):
    template_name = "incidencias/lista.html"
    context_object_name = "objetos"
    nombre_ruta = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["columnas"] = [
            self.model._meta.get_field(campo).verbose_name
            for campo in self.campos_mostrar
        ]
        contexto["filas"] = [
            {"objeto": objeto, "valores": [self.valor_campo(objeto, campo) for campo in self.campos_mostrar]}
            for objeto in contexto["objetos"]
        ]
        contexto["nombre_ruta"] = self.nombre_ruta
        contexto["nombre_entidad"] = self.model._meta.verbose_name
        return contexto


class DetalleEntidadView(FilasDeCamposMixin, DetailView):
    template_name = "incidencias/detalle.html"
    nombre_ruta = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["campos"] = self.filas(self.object)
        contexto["nombre_ruta"] = self.nombre_ruta
        contexto["nombre_entidad"] = self.model._meta.verbose_name
        return contexto


class FormularioEntidadView:
    template_name = "incidencias/formulario.html"
    nombre_ruta = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre_entidad"] = self.model._meta.verbose_name
        contexto["nombre_ruta"] = self.nombre_ruta
        return contexto

    def get_success_url(self):
        return reverse(f"web:{self.nombre_ruta}-detalle", kwargs={"pk": self.object.pk})


class CrearEntidadView(FormularioEntidadView, CreateView):
    pass


class ActualizarEntidadView(FormularioEntidadView, UpdateView):
    pass


class EliminarEntidadView(DeleteView):
    template_name = "incidencias/confirmar_eliminacion.html"
    nombre_ruta = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre_entidad"] = self.model._meta.verbose_name
        contexto["nombre_ruta"] = self.nombre_ruta
        return contexto

    def get_success_url(self):
        return reverse(f"web:{self.nombre_ruta}-lista")

    def form_valid(self, form):
        self.object = self.get_object()
        try:
            return super().form_valid(form)
        except ProtectedError:
            messages.error(
                self.request,
                "No se puede eliminar este registro porque tiene otros registros asociados.",
            )
            return HttpResponseRedirect(self.get_success_url())


class CategoriaListaView(ListaEntidadView):
    model = Categoria
    campos_mostrar = ("nombre", "habilitado")
    nombre_ruta = "categorias"


class CategoriaDetalleView(DetalleEntidadView):
    model = Categoria
    campos_mostrar = ("nombre", "descripcion", "habilitado", "created_at")
    nombre_ruta = "categorias"


class CategoriaCrearView(CrearEntidadView):
    model = Categoria
    form_class = CategoriaForm
    nombre_ruta = "categorias"


class CategoriaActualizarView(ActualizarEntidadView):
    model = Categoria
    form_class = CategoriaForm
    nombre_ruta = "categorias"


class CategoriaEliminarView(EliminarEntidadView):
    model = Categoria
    nombre_ruta = "categorias"


class DestinoListaView(ListaEntidadView):
    model = Destino
    campos_mostrar = ("nombre", "ciudad", "pais", "habilitado")
    nombre_ruta = "destinos"


class DestinoDetalleView(DetalleEntidadView):
    model = Destino
    campos_mostrar = (
        "nombre", "ciudad", "pais", "descripcion", "mejor_epoca", "habilitado", "created_at"
    )
    nombre_ruta = "destinos"


class DestinoCrearView(CrearEntidadView):
    model = Destino
    form_class = DestinoForm
    nombre_ruta = "destinos"


class DestinoActualizarView(ActualizarEntidadView):
    model = Destino
    form_class = DestinoForm
    nombre_ruta = "destinos"


class DestinoEliminarView(EliminarEntidadView):
    model = Destino
    nombre_ruta = "destinos"


class ViajeroListaView(ListaEntidadView):
    model = Viajero
    campos_mostrar = ("nombre", "correo", "nacionalidad")
    nombre_ruta = "viajeros"


class ViajeroDetalleView(DetalleEntidadView):
    model = Viajero
    campos_mostrar = ("nombre", "correo", "telefono", "nacionalidad", "created_at")
    nombre_ruta = "viajeros"


class ViajeroCrearView(CrearEntidadView):
    model = Viajero
    form_class = ViajeroForm
    nombre_ruta = "viajeros"


class ViajeroActualizarView(ActualizarEntidadView):
    model = Viajero
    form_class = ViajeroForm
    nombre_ruta = "viajeros"


class ViajeroEliminarView(EliminarEntidadView):
    model = Viajero
    nombre_ruta = "viajeros"


class PaqueteListaView(ListaEntidadView):
    model = PaqueteTuristico
    campos_mostrar = ("nombre", "destino", "categoria", "precio", "habilitado")
    nombre_ruta = "paquetes"


class PaqueteDetalleView(DetalleEntidadView):
    model = PaqueteTuristico
    campos_mostrar = (
        "nombre", "descripcion", "destino", "categoria", "precio",
        "duracion_dias", "max_personas", "habilitado", "created_at"
    )
    nombre_ruta = "paquetes"


class PaqueteCrearView(CrearEntidadView):
    model = PaqueteTuristico
    form_class = PaqueteTuristicoForm
    nombre_ruta = "paquetes"


class PaqueteActualizarView(ActualizarEntidadView):
    model = PaqueteTuristico
    form_class = PaqueteTuristicoForm
    nombre_ruta = "paquetes"


class PaqueteEliminarView(EliminarEntidadView):
    model = PaqueteTuristico
    nombre_ruta = "paquetes"


class ReservaListaView(ListaEntidadView):
    model = Reserva
    queryset = Reserva.objects.select_related("viajero", "paquete")
    campos_mostrar = ("viajero", "paquete", "fecha_inicio", "cantidad_personas", "estado")
    nombre_ruta = "reservas"


class ReservaDetalleView(DetalleEntidadView):
    model = Reserva
    queryset = Reserva.objects.select_related("viajero", "paquete")
    campos_mostrar = (
        "viajero", "paquete", "fecha_inicio", "cantidad_personas", "precio_total",
        "estado", "created_at"
    )
    nombre_ruta = "reservas"


class ReservaCrearView(CrearEntidadView):
    model = Reserva
    form_class = ReservaForm
    nombre_ruta = "reservas"


class ReservaActualizarView(ActualizarEntidadView):
    model = Reserva
    form_class = ReservaForm
    nombre_ruta = "reservas"


class ReservaEliminarView(EliminarEntidadView):
    model = Reserva
    nombre_ruta = "reservas"


class ResenaListaView(ListaEntidadView):
    model = Resena
    queryset = Resena.objects.select_related("destino", "viajero")
    campos_mostrar = ("destino", "viajero", "puntuacion", "created_at")
    nombre_ruta = "resenas"


class ResenaDetalleView(DetalleEntidadView):
    model = Resena
    queryset = Resena.objects.select_related("destino", "viajero")
    campos_mostrar = ("destino", "viajero", "puntuacion", "comentario", "created_at")
    nombre_ruta = "resenas"


class ResenaCrearView(CrearEntidadView):
    model = Resena
    form_class = ResenaForm
    nombre_ruta = "resenas"


class ResenaActualizarView(ActualizarEntidadView):
    model = Resena
    form_class = ResenaForm
    nombre_ruta = "resenas"


class ResenaEliminarView(EliminarEntidadView):
    model = Resena
    nombre_ruta = "resenas"
