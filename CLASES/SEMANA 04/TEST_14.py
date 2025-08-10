"""Diccionario en python"""
"""
del:elimina un key y su valor del diccionario
"""
estudiante={"nombre": "Matias","edad":25,"promedio":17}

estudiante["distrito"]="miraflores"

del estudiante["edad"]
del estudiante["promedio"]
print("diccionario actualizado: {}".format(estudiante))

estudiante_alfa = {"nombre": "Matías", "edad": 26, "notas":[12, 16, 11, 18, 10], "padres": {"papa": "Luis", "mama": "Valeria"}}