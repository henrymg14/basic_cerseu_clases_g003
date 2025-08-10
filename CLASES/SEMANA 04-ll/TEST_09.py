"""usando propiedades string"""
from pprint import pprint

nombre=input("nombre: ")
apellido=input("apellido: ")
nombre_com=nombre+" "+apellido
t_nom_com=len(nombre_com)
print("El tamaño del nombre completo es: ",nombre_com)
print("El nombre completo en mayusculas es: ",nombre_com.upper())
if len(nombre_com)>len(apellido):
    print("El tamaño del nombre es mas largo que el apellido")
elif len(nombre_com)<len(apellido):
    print("El nombre es menor que el apellido")
else:
    print("El nombre y el apellido son de igual tamaño")







