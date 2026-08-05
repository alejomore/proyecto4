from django.shortcuts import render

from .api import (
    obtener_productos,
    obtener_clientes,
    obtener_devoluciones,
    obtener_movimientos,
)


def index(request):

    productos = obtener_productos()
    clientes = obtener_clientes()
    devoluciones = obtener_devoluciones()
    movimientos = obtener_movimientos()

    context = {
        "title": "Inicio",
        "total_productos": len(productos),
        "total_clientes": len(clientes),
        "total_devoluciones": len(devoluciones),
        "total_movimientos": len(movimientos),
    }

    return render(
        request,
        "homepage/index.html",
        context,
    )