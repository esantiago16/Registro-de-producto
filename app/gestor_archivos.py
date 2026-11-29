import json


def guardar_inventario (lista_herramientas):    
    with open("inventario.json", "w") as archivo:
        json.dump(lista_herramientas,archivo, indent= 4)
    return "Herramienta guardada en inventario"

def cargar_inventario():
    try:
        with open("inventario.json", "r") as archivo:
            datos = json.load(archivo)
            return datos
    
    except FileNotFoundError:
        return []