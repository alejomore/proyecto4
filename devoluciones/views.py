from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
import json

from .api import (
    obtener_devoluciones,
    obtener_clientes,
    obtener_productos,
    obtener_devolucion,
    obtener_detalle_devolucion,
    registrar_devolucion,
)


@login_required(login_url="login")
def index(request):

    devoluciones = obtener_devoluciones()

    return render(
        request,
        "devoluciones/index.html",
        {
            "title": "Devoluciones",
            "devoluciones": devoluciones,
        },
    )


@login_required(login_url="login")
def create(request):

    if request.method == "POST":

        data = {
            "cliente_id": int(request.POST.get("cliente")),

            # Si luego tu API recibe el id del usuario,
            # aquí ya queda preparado.
            "usuario_id": request.user.id,

            "motivo": request.POST.get("motivo"),

            "productos": json.loads(
                request.POST.get("productos_json")
            )
        }

        registrar_devolucion(data)

        return redirect("devoluciones")

    clientes = obtener_clientes()
    productos = obtener_productos()

    return render(
        request,
        "devoluciones/create.html",
        {
            "title": "Registrar devolución",
            "clientes": clientes,
            "productos": productos,
        },
    )


@login_required(login_url="login")
def detail(request, id):

    devolucion = obtener_devolucion(id)

    detalles = obtener_detalle_devolucion(id)

    return render(
        request,
        "devoluciones/detail.html",
        {
            "title": "Detalle de devolución",
            "devolucion": devolucion,
            "detalles": detalles,
        },
    )