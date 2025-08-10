from six import print_
"""
1. El valor de ‘¡HI TuNombre Apellido!’ imprimirlo por pantalla, el texto debe ser un
string y deberás guardarlo en una variable llamada mi_saludo. Tu nombre completo
debe estar en otra variable.
"""
mi_saludo="hi"
nombre_completo=  "Henry Gaona"
print(" ¡ ",mi_saludo,nombre_completo," ¡ ")
"""
2.Crea una variable tipo int. Luego, multiplica por 10 y restarle el valor de 10. Debes
hacer todo esto en dos pasos. Finalmente convertirlo a float y mostrar el resultado
por pantalla y el tipo de variable también.
"""

var1=15
operacion=float(var1*10-10)
print(operacion)
print(type(operacion))

"""
3. Crear una variable tipo string, luego súmala con otra variable tipo int, para esto
convertir una de las variables para realizar este procedimiento sin errores. Mostrar la
suma en pantalla.
"""

var2="145"
var3=58
#Conversión de entero a string
varsuma = int(var2)+var3
print(varsuma)
print(type(varsuma))

"""
4.Hallar el volumen de una esfera, cada dato requerido para hallar el volumen debe
estar en una variable. Mostrar el volumen por pantalla indicándoselo al usuario.
Considera a π = 3.14159
La fórmula para calcular el volumen de una esfera es: V = (4/3) . π . r ^3
Y finalmente deberá verse lo siguiente:
Radio de la esfera: 5.5
Volumen de la esfera: 696.91
"""
pi=3.14159
radio=5.5
volumen=4/3*(pi*pow(radio,3))
print("radio:",radio)
print("El voluman de la esfera  es : ",format(volumen,f".2f"))

"""
5.Crear un programa que inicia creando un sueldo en una variable, sepamos si es par o
impar mediante un mensaje. Utilizar módulo y condicional (if).
"""
sueldo=1355

if sueldo%2==0:
    print("par : ",sueldo)
else:
 print("impar: ",sueldo)


 """
 6. Calcular la media de 5 datos (floats), cada dato debe estar en una variable y la media
también. Mostrar el resultado en pantalla y el tipo de dato también mostrarlo.
 """

 var10=45
 var11=74
 var12=135
 var13=175
 var14=195
 Media = (var10+var11+var12+var13+var14)/5
 print(Media)
 print(type(Media))
"""
7.De 3 números asignados mayores a 30 (entre positivos y negativos tú los propones) a
3 variables, se pide hallar la suma de los valores de los módulos con 3, 5, y 7
respectivamente, mostrar en pantalla el valor de la suma.
"""

modulo1=40%3
modulo2=50%5
modulo3=60%7
sumModulos=modulo1+modulo2+modulo3
print("suma de modulos",sumModulos)

"""
8.Usando la condicional if imprimir por pantalla si una lista ([]) está vacía o no,
comprobar con una lista vacía y otra con una lista con dato al menos ([dato_1, dato_2]).
"""
lista=[]
if len(lista)==0:
    print("lista vacia")
else:
 print("lista no vacia")
lista=[1,2]
if len(lista)==0:
    print("lista vacia")
else:
 print("lista no vacia")

 """
9.Elevar una base al exponente de 6 (que estará dentro una variable), este número el
cual su valor estará asignado a una variable y luego restar este mismo valor multiplicado
por dos (usar pow o **). Mostrar el resultado final en pantalla.
 """
 base=3
 exponente=6
 resultado=base**exponente
 resultadofinal=resultado*2-resultado
 print(resultadofinal)

"""
10. Crear un programa que tome un número flotante en una variable con 6
decimales y se imprima de diferentes modos:
- 1 decimal
- 2 decimales
- 4 decimales
"""
 numero=120.564897
 print("El numero con 1 decimal es : ",format(numero,f".1f"))
 print("El numero con 2 decimales es : ",format(numero,f".2f"))
 print("El numero con 4 decimales es : ",format(numero,f".4f"))

"""
11. Identificar qué tipo de dato se obtiene al elevar tu edad con exponente 5 y luego
dividirlo por 10. Mostrar el resultado de su módulo con 3 en pantalla
"""
#Modulo de edad
print(" 10. modulo edad")
edad=29
exponente=5
resultado=edad**exponente
resultadofinal=resultado/10
moduloedad=resultadofinal%3
print(moduloedad)
"""
12  
12. Escribe un programa que almacene información de un producto: Tu nombre,
nombre del producto, precio unitario (float), cantidad (int) e imprimirá finalmente algo
como lo siguiente:
Buen día Nombre, el detalle de su compra es el siguiente:
- Producto: Pollo a la brasa
- Precio unitario: 50.50
- Cantidad: 2
- Total a pagar: 101
"""
nombre="Henry"
nombre_producto="Pollo a la brasa"
precio_unitario=50.50
cantidad=2
preciofinal=precio_unitario*cantidad
print(f"Buen dia {nombre} el detalle de su compra es el siguiente:")
print(nombre_producto)
print("precio_unitario:",precio_unitario)
print("cantidad:",cantidad)
print("Total a pagar:",preciofinal)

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
