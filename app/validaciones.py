def validar_nombre(nombre):
    return not nombre == " " and not len(nombre) < 3
    
def validar_cantidad(cantidad):
        return not cantidad <= 0

def validar_precio(precio):
        return not precio <= 0
           


