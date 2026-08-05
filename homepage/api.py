import requests

from django.conf import settings

API_URL = settings.API_URL


def obtener_productos():

    response = requests.get(f"{API_URL}/productos/")
    return response.json()


def obtener_clientes():

    response = requests.get(f"{API_URL}/clientes/")
    return response.json()


def obtener_devoluciones():

    response = requests.get(f"{API_URL}/devoluciones/")
    return response.json()


def obtener_movimientos():

    response = requests.get(f"{API_URL}/inventario/")
    return response.json()