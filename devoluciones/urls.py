from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.index,
        name="devoluciones",
    ),

    path(
        "nueva/",
        views.create,
        name="crear_devolucion",
    ),

    path(
        "<int:id>/",
        views.detail,
        name="detalle_devolucion",
    ),

]