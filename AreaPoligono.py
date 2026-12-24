"""
Autora: Basileia26
Programa: Cálcula el área de un polígono
Fecha: 23/12/2026
"""

def areapoligono(figura):
    if figura == 1:
        base = float(input("Indica cuanto mide la base"))
        altura = float(input("Indica cuanto mide la altura"))
        return (base * altura) / 2

    elif figura == 2:
        lado = float(input("Indica cuanto mide el lado"))
        return lado ** 2

    elif figura == 3:
        base = float(input("Indica cuanto mide la base"))
        altura = float(input("Indica cuanto mide la altura"))
        return base * altura

    else:

       return None

opcion = int(input("De que figura geometrica quieres calcular su área: 1. Triángulo 2. Cuadrado 3. Rectángulo (Indicalo con el número)"))
area = areapoligono(opcion)

if area is not None:
    print(f"El área calculada es: {area}")
else:
    print("La opción indicada no es una opción válida")
