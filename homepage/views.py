from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .api import (
    obtener_productos,
    obtener_clientes,
    obtener_devoluciones,
    obtener_movimientos,
)


def login_view(request):
    if request.user.is_authenticated:
        return redirect("index")

    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)
            return redirect("index")

        error = "Usuario o contraseña incorrectos."

    return render(
        request,
        "login.html",
        {
            "error": error,
        },
    )


@login_required(login_url="login")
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


def logout_view(request):
    logout(request)
    return redirect("login")