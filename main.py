import sys

from gestor_archivos import cargar_inventario, guardar_inventario
from herramientas import Herramienta
from validaciones import validar_cantidad, validar_nombre, validar_precio

lista_herramientas = cargar_inventario()

def mostrar_menu():
        print("Menu Principal")
        print("1.Agregar Herramienta")
        print("2.Ver inventario")
        print("3.Salir")
    
    
while True:
    mostrar_menu()
    
    try:
        seleccion = int(input("Elije una opcion: "))
    except ValueError:
        print("Solo puedes ingresar números")
        continue

    if seleccion == 1:
            
            while True:
                herramienta = input("Introduce el nombre de la herramienta: ").strip().title()
                if validar_nombre(herramienta):
                 break
                else:
                 print("El nombre no puede estar vacio y debe tener mas de 3 letras")

            while True:
                try: 
                    cantidad = int(input("Cuantas cantides tienes de la herramienta: "))
                    if validar_cantidad(cantidad):
                        break
                    else:
                        print("El numero debe ser positivo")
                except ValueError:
                    print("Error , deben ser numeros")                 
            
            while True :
                try:
                    precio = int(input("Que precio por unidad tiene la herramienta: "))
                    if validar_precio(precio):
                        print("!Registro Exitoso!")
                        break
                    else :
                        print("El numero debe ser positivo")
                except ValueError:
                    print("Error , deben ser numeros")

            herramientas = Herramienta(herramienta,cantidad,precio)
            diccionario = herramientas.a_diccionario()
            lista_herramientas.append(diccionario)
            guardar_inventario(lista_herramientas)


    if seleccion == 2 :
        print("INVENTARIO DE HERRAMIENTAS :\n")
        for item in lista_herramientas:
            herra = Herramienta(item["herramienta"], item["cantidad"], item["precio"])
            print(herra.ver_detalle())
            print("-"*20)
            
    if seleccion == 3 :
        print ("Gracias")
        salir = input("Deseas volver al menu principal?: ")

        while True:
            if salir == "si":
                break
            elif salir == "no":
                print("!Hasta pronto!")
                sys.exit()
            else:
                print("Error : selecciona Si o No ")
                salir = input("Deseas volver al menu principal?: ")                          