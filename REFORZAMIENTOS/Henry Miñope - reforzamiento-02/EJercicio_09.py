"""
9.Elevar una base al exponente de 6 (que estará dentro una variable), este número el
cual su valor estará asignado a una variable y luego restar este mismo valor multiplicado
por dos (usar pow o **). Mostrar el resultado final en pantalla.
"""
base=3
exponente=6
potencia=pow(base,exponente)
resultadofinal = potencia * 2 - potencia
print(resultadofinal)