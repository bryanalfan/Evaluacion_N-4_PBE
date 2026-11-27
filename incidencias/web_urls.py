from django.urls import path

from . import web_views as views

app_name = "web"

urlpatterns = [
    path("categorias/", views.CategoriaListaView.as_view(), name="categorias-lista"),
    path("categorias/nueva/", views.CategoriaCrearView.as_view(), name="categorias-crear"),
    path("categorias/<int:pk>/", views.CategoriaDetalleView.as_view(), name="categorias-detalle"),
    path("categorias/<int:pk>/editar/", views.CategoriaActualizarView.as_view(), name="categorias-editar"),
    path("categorias/<int:pk>/eliminar/", views.CategoriaEliminarView.as_view(), name="categorias-eliminar"),
    path("destinos/", views.DestinoListaView.as_view(), name="destinos-lista"),
    path("destinos/nuevo/", views.DestinoCrearView.as_view(), name="destinos-crear"),
    path("destinos/<int:pk>/", views.DestinoDetalleView.as_view(), name="destinos-detalle"),
    path("destinos/<int:pk>/editar/", views.DestinoActualizarView.as_view(), name="destinos-editar"),
    path("destinos/<int:pk>/eliminar/", views.DestinoEliminarView.as_view(), name="destinos-eliminar"),
    path("viajeros/", views.ViajeroListaView.as_view(), name="viajeros-lista"),
    path("viajeros/nuevo/", views.ViajeroCrearView.as_view(), name="viajeros-crear"),
    path("viajeros/<int:pk>/", views.ViajeroDetalleView.as_view(), name="viajeros-detalle"),
    path("viajeros/<int:pk>/editar/", views.ViajeroActualizarView.as_view(), name="viajeros-editar"),
    path("viajeros/<int:pk>/eliminar/", views.ViajeroEliminarView.as_view(), name="viajeros-eliminar"),
    path("paquetes/", views.PaqueteListaView.as_view(), name="paquetes-lista"),
    path("paquetes/nuevo/", views.PaqueteCrearView.as_view(), name="paquetes-crear"),
    path("paquetes/<int:pk>/", views.PaqueteDetalleView.as_view(), name="paquetes-detalle"),
    path("paquetes/<int:pk>/editar/", views.PaqueteActualizarView.as_view(), name="paquetes-editar"),
    path("paquetes/<int:pk>/eliminar/", views.PaqueteEliminarView.as_view(), name="paquetes-eliminar"),
    path("reservas/", views.ReservaListaView.as_view(), name="reservas-lista"),
    path("reservas/nueva/", views.ReservaCrearView.as_view(), name="reservas-crear"),
    path("reservas/<int:pk>/", views.ReservaDetalleView.as_view(), name="reservas-detalle"),
    path("reservas/<int:pk>/editar/", views.ReservaActualizarView.as_view(), name="reservas-editar"),
    path("reservas/<int:pk>/eliminar/", views.ReservaEliminarView.as_view(), name="reservas-eliminar"),
    path("resenas/", views.ResenaListaView.as_view(), name="resenas-lista"),
    path("resenas/nueva/", views.ResenaCrearView.as_view(), name="resenas-crear"),
    path("resenas/<int:pk>/", views.ResenaDetalleView.as_view(), name="resenas-detalle"),
    path("resenas/<int:pk>/editar/", views.ResenaActualizarView.as_view(), name="resenas-editar"),
    path("resenas/<int:pk>/eliminar/", views.ResenaEliminarView.as_view(), name="resenas-eliminar"),
]
