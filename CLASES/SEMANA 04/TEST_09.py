"""Listas en python"""
from itertools import count

"""
Listas,
copy(): obetener todos los elementos de una lista a otra nueva lista
  
"""
var_1 = ["SqlServer","RDS","MYSQL","POSTGRESQL", "SQLITE"]
var_2= var_1.copy()
print("Elementos de mi nueva lista: {}".format(var_2))
var_2.append("SQLITE")
print("mi lista actualizada: {}".format(var_2))

print("Lista original: {}".format(var_1))