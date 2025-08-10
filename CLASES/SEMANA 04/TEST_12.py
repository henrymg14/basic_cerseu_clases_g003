"""PArticipacion"""

"""Requisitos: """

persona_01 = []  #inicio una lista vacía
persona_02 = []
"""Agregar datos a la lista"""
"""
datos persona_01 
"""
persona_01.append("Carlos")
persona_01.append("Suyon")
persona_01.append(35)
persona_01.append("Contador")
"""
datos persona_02 
"""
persona_02.append("Cesar")
persona_02.append("Seclen")
persona_02.append(28)
persona_02.append("Ingeniero")

suma_litas=persona_01+persona_02
print("Suma de lista final: {}".format(suma_litas ))
suma_litas.reverse()
print("Datos al reves actualizados: {}".format(suma_litas))

del suma_litas[5]
del suma_litas[2]
print("nueva lista eliminando la edad de la primera y el apellido del segundo : {}".format(suma_litas))

suma_litas[0] = "Medico"
print(suma_litas)

