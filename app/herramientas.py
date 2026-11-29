class Herramienta:
    def __init__ (self,herramienta,precio,cantidad):
        self.herramienta = herramienta
        self.precio = precio
        self.cantidad = cantidad

    def ver_detalle(self):
        return f"Herramienta : {self.herramienta.title()}\nCantidad: {self.cantidad} unidades en inventario \nPrecio:{self.precio} por unidad"
        
    
    def a_diccionario(self):
        return {
            "herramienta": self.herramienta,
            "precio": self.precio,
            "cantidad": self.cantidad
        }

