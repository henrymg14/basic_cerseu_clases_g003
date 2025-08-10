"""
1. Escriba un programa donde tendrá los siguientes requisitos (4 ptos):
Reglas:
- Crear una función llamada procesar_notas(estudiantes) la cual va a recibir
un diccionario donde las claves serán los nombres de los estudiantes y sus
valores serán listas con 3 notas.
- Calcular el promedio de cada estudiante.
- Devolver un nuevo diccionario donde la clave sea el nombre del estudiante
y el valor sea otro diccionario con:
promedio: que será el promedio de notas
estado: “aprobado” si es mayor o igual a 11, “desaprobado” si es menor
- Mostrar en pantalla el estudiante con mayor promedio


"""


def procesar_notas(estudiantes):
    # Procesar las notas de cada estudiante
    resultados = {}
    for nombre, notas in estudiantes.items():
        promedio = sum(notas) / len(notas)
        estado = "aprobado" if promedio >= 11 else "desaprobado"
        resultados[nombre] = {
            "promedio": promedio,
            "estado": estado
        }

    # Encontrar el estudiante con mayor promedio

    mayor_nombre = " "
    mayor_promedio = 0

    for nombre, datos in resultados.items():
        if datos["promedio"] > mayor_promedio:
            mayor_promedio = datos["promedio"]
            mayor_nombre = nombre

    return resultados

# Ejemplo de uso:
notas_estudiantes = {
    "Juan": [12, 15, 18],
    "María": [10, 8, 12],
    "Pedro": [14, 16, 20],
    "Ana": [8, 9, 10]
}

resultados = procesar_notas(notas_estudiantes)
print("\nResultados completos:")
for estudiante, datos in resultados.items():
    print(f"{estudiante}: {datos}")