import requests

from django.conf import settings

API_URL = settings.API_URL


# ==============================
# Devoluciones
# ==============================
def obtener_devoluciones():

    response = requests.get(
        f"{API_URL}/devoluciones/"
    )

    return response.json()


def obtener_devolucion(devolucion_id):

    response = requests.get(
        f"{API_URL}/devoluciones/{devolucion_id}"
    )

    return response.json()


def registrar_devolucion(data):

    response = requests.post(
        f"{API_URL}/devoluciones/",
        json=data
    )

    return response.json()


# ==============================
# Detalle devoluciones
# ==============================
def obtener_detalle_devolucion(devolucion_id):

    response = requests.get(
        f"{API_URL}/detalle_devoluciones/{devolucion_id}"
    )

    return response.json()


# ==============================
# Clientes
# ==============================
def obtener_clientes():

    response = requests.get(
        f"{API_URL}/clientes/"
    )

    return response.json()


# ==============================
# Productos
# ==============================
def obtener_productos():

    response = requests.get(
        f"{API_URL}/productos/"
    )

    return response.json()