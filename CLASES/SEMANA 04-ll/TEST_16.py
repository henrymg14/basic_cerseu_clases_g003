"""Programación funcional"""

"""
Requisitos:
- Crear una función que multiplcará 4 valores (int y floats)
- La función tendrá un parámetro o que contendrá un valor
- Mostrar 2 casos donde ese ingresó los valores donde uno no afectará el valor del parámetro
que ya contiene un valor y otro donde si lo estará afectando

correo: docente.cerseu.unmsm@gmail.com
asunto: partipación para práctica 02
tiempo máximo de entrega: media noche
"""


"""Funciones"""

var_1 = 4
var_2 = 2


"""Input: dos variables que pasarán por parámetro de la función
a, b: parámetros de la función: 'sumar'
"""

def multiplicar(a, b, c=5.6, d=3.8):
    return a * b * c * d

resultado = multiplicar(var_1, var_2)
"""Output: Lo que retorna la función"""
print(resultado)

resultado_2 = multiplicar( 5, 8,1.2,3.7)
print(resultado_2)

