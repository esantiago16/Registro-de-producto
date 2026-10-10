

def validar_nombre(nombre):
    if nombre == " " or len(nombre) < 3:
        return False
    return True
    
def validar_cantidad(cantidad):
        if cantidad <= 0 :
            return False
        return True
      


def validar_precio(precio):
        if precio <= 0 :
            return False
        return True


