
"""
13. Crea un programa que convierta una temperatura en grados Celsius a Fahrenheit.
La fórmula que tiene que tener en cuenta es la siguiente:

F = (C * 9)/5 + 32
Deberá imprimir algo como lo siguiente:
La temperatura en °C: 30
Temperatura en Fahrenheit: 86.00
Realizarlo con dos distintos datos para la temperatura en Celsius (usar dos variables
iniciales para obtener dos temperaturas finales en Fahrenheit)
"""
Celsius=30
Celsius2=86.00

F = (Celsius * 9)/5 + 32
Fahrenheit=(Celsius2 * 9)/5 + 32
print("-----------")
print("Temperatura en Celsius: ",Celsius)
print("Temperatura en Fahrenheit: ",F)
print("-----------")
print("Temperatura en Celsius2: ",Celsius2)
print("Temperatura en Fahrenheit: ",format(Fahrenheit,f".2f"))
