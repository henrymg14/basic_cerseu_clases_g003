"""Listas en python"""
from itertools import count

"""
Listas,
count(): cavntidad de veces que se repite un elemento dentro de una lista
"""
var_1 =["Python","JavaScript","JAVA","PHP","TypeScript"]

var_1.append("Python")
var_1.append("Python")
var_1.append("Python")
var_1.append("Python")
var_1.append("NodeJS")

print("Lista actualizada: {}".format(var_1))
print("cantidad de veces que se repite 'Python': {}".format(var_1.count("Python")))
print("cantidad de veces que se repite 'NodeJS': {}".format(var_1.count("NodeJS")))
