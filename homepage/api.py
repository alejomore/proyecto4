import requests

from django.conf import settings

API_URL = settings.API_URL


def obtener_productos():

    response = requests.get(f"{API_URL}/productos/")
    productos = response.json()

    imagenes = {

        "bife de chorizo": "bife de chorizo.png",

        "carne molida": "carne molida.png",

        "chorizo argentino": "chorizo argentino.png",

        "chorizo cuencano": "chorizo cuencano.png",

        "chorizo paisa": "chorizo paisa.png",

        "chorizo parrillero": "chorizo parrillero.png",

        "chuleta centro": "chuleta centro.png",

        "codillo": "codillo.png",

        "costilla res": "costilla res.png",


        "entraña": "entrana.png",

        "entraña": "entrana.png",

        "jamon americano": "jamon americano.png",

        "jamón americano": "jamon americano.png",

        "lomo de asado": "lomo de asado.png",

        "lomo fino cerdo": "lomo fino cerdo.png",

        "lomo fino entero": "lomo fino entero.png",

        "longaniza criolla": "longaniza criolla.png",

        "morcilla": "morcilla.png",

        "osobuco": "osobuco.png",

        "pajarilla": "pajarilla.png",

        "panceta": "panceta.png",

        "papada": "papada.png",

        "pepperoni": "pepperoni.png",

        "picaña cerdo": "picana cerdo.png",  

        "pulpa blanca": "pulpa blanca.png",

        "picaña uruguaya": "picana uruguaya.png",

        "pierna de cerdo": "pierna de cerdo.png",

        "picaña res": "picana res.png",

        "pulpa prieta": "pulpa prieta.png",

        "salchicha alemana": "salchicha alemana.png",

        "tomahawk res": "tomahawk res.png", 

        "costilla de cerdo": "costilla de cerdo.png", 

        "butifarra": "butifarra.png", 

        "carne de res": "carne de res.png", 

        "carne del carnicero": "carne del carnicero.png", 

        "costilla san luis": "costilla san luis.png",


    }

    for producto in productos:

        nombre = producto.get("nombre", "").strip().lower()

        producto["imagen_local"] = imagenes.get(nombre)

    return productos


def obtener_clientes():

    response = requests.get(f"{API_URL}/clientes/")
    return response.json()


def obtener_devoluciones():

    response = requests.get(f"{API_URL}/devoluciones/")
    return response.json()


def obtener_movimientos():

    response = requests.get(f"{API_URL}/inventario/")
    return response.json()