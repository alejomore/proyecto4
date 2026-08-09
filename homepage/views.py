from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

import unicodedata

from .api import (
    obtener_productos,
    obtener_clientes,
    obtener_devoluciones,
    obtener_movimientos,
)


# ============================================================
# NORMALIZAR NOMBRES
# ============================================================

def normalizar_nombre(nombre):

    if not nombre:
        return ""

    nombre = unicodedata.normalize("NFD", str(nombre))

    nombre = "".join(
        caracter
        for caracter in nombre
        if unicodedata.category(caracter) != "Mn"
    )

    return nombre.lower().strip()


# ============================================================
# IMÁGENES DE PRODUCTOS
# ============================================================

IMAGENES_PRODUCTOS = {

    "bife de chorizo":
        "img/productos/bife de chorizo.png",

    "butifarra":
        "img/productos/butifarra.png",

    "carne de res":
        "img/productos/carne de res.png",

    "carne del carnicero":
        "img/productos/carne del carnicero.png",

    "carne molida":
        "img/productos/carne molida.png",

    "chorizo argentino":
        "img/productos/chorizo argentino.png",

    "chorizo cuencano":
        "img/productos/chorizo cuencano.png",

    "chorizo paisa":
        "img/productos/chorizo paisa.png",

    "chorizo parrillero":
        "img/productos/chorizo parrillero.png",

    "chuleta centro":
        "img/productos/chuleta centro.png",

    "codillo":
        "img/productos/codillo.png",

    "costilla de cerdo":
        "img/productos/costilla de cerdo.png",

    "costilla res":
        "img/productos/costilla res.png",

    "costilla de res":
        "img/productos/costilla res.png",

    "costilla san luis":
        "img/productos/costilla san luis .png",

    "entrana":
        "img/productos/entrana.png",

    "jamon americano":
        "img/productos/jamon americano.png",

    "lomo de asado":
        "img/productos/lomo de asado.png",

    "lomo fino de cerdo":
        "img/productos/lomo fino de cerdo.png",

    "lomo fino cerdo":
        "img/productos/lomo fino cerdo.png",

    "lomo fino entero":
        "img/productos/lomo fino entero.png",

    "longaniza criolla":
        "img/productos/longaniza criolla.png",

    "morcilla":
        "img/productos/morcilla.png",

    "osobuco":
        "img/productos/osobuco.png",

    "pajarilla":
        "img/productos/pajarilla.png",

    "panceta":
        "img/productos/panceta.png",

    "papada":
        "img/productos/papada.png",

    "pepperoni":
        "img/productos/pepperoni.png",

    "picana cerdo":
        "img/productos/picana cerdo.png",

    "picana res":
        "img/productos/picana res.png",

    "picana uruguay":
        "img/productos/picana uruguaya.png",

    "pierna de cerdo":
        "img/productos/pierna de cerdo.png",

    "pulpa blanca":
        "img/productos/pulpa blanca.png",

    "pulpa prieta":
        "img/productos/pulpa prieta.png",

    "salchicha alemana":
        "img/productos/salchicha alemana.png",

    "tomahawk":
        "img/productos/tomahawk res.png",

    "tomahawk res":
        "img/productos/tomahawk res.png",
}


# ============================================================
# LOGIN
# ============================================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect("index")

    error = None

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:

            login(request, user)

            next_url = request.GET.get("next")

            if next_url:
                return redirect(next_url)

            return redirect("index")

        error = "Usuario o contraseña incorrectos."

    return render(
        request,
        "homepage/login.html",
        {
            "title": "Iniciar sesión",
            "error": error,
        },
    )


# ============================================================
# LOGOUT
# ============================================================

def logout_view(request):

    logout(request)

    return redirect("catalogo")


# ============================================================
# DASHBOARD / INICIO
# ============================================================

@login_required(login_url="/")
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


# ============================================================
# CATÁLOGO
# ============================================================

def catalogo(request):

    productos = obtener_productos()

    categoria = request.GET.get("categoria")

    # --------------------------------------------------------
    # FILTRO POR CATEGORÍA
    # --------------------------------------------------------

    if categoria:

        categoria_normalizada = normalizar_nombre(categoria)

        productos = [
            producto
            for producto in productos
            if normalizar_nombre(
                producto.get("categoria", "")
            ) == categoria_normalizada
        ]

    # --------------------------------------------------------
    # ASIGNAR IMAGEN LOCAL
    # --------------------------------------------------------

    for producto in productos:

        nombre = normalizar_nombre(
            producto.get("nombre", "")
        )

        producto["imagen_local"] = IMAGENES_PRODUCTOS.get(
            nombre
        )

    return render(
        request,
        "homepage/catalogo.html",
        {
            "title": "Catálogo",
            "productos": productos,
            "categoria_actual": categoria,
        },
    )


# ============================================================
# DETALLE DEL PRODUCTO
# ============================================================

def producto_detail(request, id):

    productos = obtener_productos()

    producto = next(
        (
            producto
            for producto in productos
            if str(producto.get("id")) == str(id)
        ),
        None,
    )

    # --------------------------------------------------------
    # PRODUCTO NO ENCONTRADO
    # --------------------------------------------------------

    if not producto:

        messages.error(
            request,
            "El producto solicitado no existe.",
        )

        return redirect("catalogo")

    # --------------------------------------------------------
    # BUSCAR IMAGEN
    # --------------------------------------------------------

    nombre = normalizar_nombre(
        producto.get("nombre", "")
    )

    producto["imagen_local"] = IMAGENES_PRODUCTOS.get(
        nombre
    )

    return render(
        request,
        "homepage/producto_detail.html",
        {
            "title": producto.get(
                "nombre",
                "Producto",
            ),
            "producto": producto,
        },
    )