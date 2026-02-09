print("cls")

import math

def calcular_distancia():
    print("--- 1. PEDIR DATOS ---")
    x1 = float(input("Ingresar x1: "))
    y1 = float(input("Ingresar y1: "))
    x2 = float(input("Ingresar x2: "))
    y2 = float(input("Ingresar y2: "))

    print(f"\nPuntos ingresados: P1({x1}, {y1}) y P2({x2}, {y2})")

 
    diferencia_x = math.pow(x2 - x1, 2)
    diferencia_y = math.pow(y2 - y1, 2)
    
    distancia = math.sqrt(diferencia_x + diferencia_y)

    print("-------------imprimir------------")
    print(f"La distancia (d) es: {distancia}")
    
  
calcular_distancia()