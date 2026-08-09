from django.urls import path
from . import views

urlpatterns = [

    # Catálogo público
    path(
        "",
        views.catalogo,
        name="catalogo",
    ),

    # Login
    path(
        "login/",
        views.login_view,
        name="login",
    ),

    # Panel principal
    path(
        "index/",
        views.index,
        name="index",
    ),

    # Cerrar sesión
    path(
        "logout/",
        views.logout_view,
        name="logout",
    ),

    # Detalle de producto
    path(
        "producto/<int:id>/",
        views.producto_detail,
        name="producto_detail",
    ),
]