"""
Intervención:
Requisitos:
- Dentro de una empresa se va a solicitar pedir el nombre y apellido del empleado (input)
- Distrito de residencia ingresado por teclado
- Sueldo y calculo del bono final de año, que será el triple del sueldo mensual menos el 10% del sueldo
- Todos estos datos se van a ingresar a un diccionario
- Asignar a 3 variables los valores del diccionario
- Mostrar por la terminal (output) el mensaje de: "'Nombre' 'Apellido', recibirá 'bono' soles de fin de año"

OJO:
* Hora máxima de entrega 7 pm
* Correo a enviar: docente.cerseu.unmsm@gmail.com
* Asunto: Intervención para práctica 02
* Adjuntar archivo .py y screemshot de resultados
"""

"""Entrada y salida en python"""
nombre=input("nombre: ")
apellido=input("apellido: ")
distrito=input("distrito: ")

empleado={"nombre":nombre,"Apellido": apellido}
empleado["bono"]=1500
bonofinal=(empleado["bono"]*3)-(empleado["bono"]*.10)

print("'Nombre': {} 'Apellido':  {}, recibirá 'bono' {} soles de fin de año".format(nombre,apellido,bonofinal))
