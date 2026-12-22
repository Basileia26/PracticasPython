"""
Autora: Basileia26
Programa: Fizz Buzz
Fecha: 22/12/2026
Nivel: Fácil
"""

for number in range (1,101):
    if number % 3 == 0 and number % 5 == 0: #Se pone primero porque cualquier múltiplo de 15 lo es de 3 y de 5
        print ("fizzbuzz")
    elif number % 3 == 0:
        print("fizz")
    elif number % 5 == 0:
        print("buzz")
    else:
        print(number)
