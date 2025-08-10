"""
Requisitos:

1. Crear dos varaibles para los valores de nombre, profesión y ciudad
2. Crear 2 varialbes para la remuneración de enero y febrero (más de 1500)
3. Crear 1 variable donde se sumará el ingreso de los dos meses de enero y febrero
4. Mostrar en pantalla el mensaje de:

"Hola soy 'nombre' mi profesión es 'profesión' y mi remnuneración acumulada es de 'remuneracion_total''"
"""
from tkinter.messagebox import IGNORE

nombre="Henry"
profesión="Ingeniero"
ciudad="chiclayo"
enero=2000
febrero=1800
remuneracion_total=enero+febrero
print(" Hola soy {} mi profesión es {} y mi remnuneración acumulada es de: {} ".format(nombre,profesión,remuneracion_total))