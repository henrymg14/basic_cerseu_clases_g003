"""
2. Usando el concepto de funciones (3 ptos):
Reglas:
- Crear una función normalizar_nombres(nombres)
- El parámetro recibe una lista de string de nombres (6 como mínimo)
- Este quitará el espacio antes y después si lo hubiera
- Convierte en tipo título
- Si hubiera más nombre los debe separar (si debe haber el caso)
- Devuelve también eliminando duplicados manteniendo el orden de la primera
- No mutará la lista original
"""



def normalizar_nombres(nombres):

    # Validación mínima de 6 nombres
    if len(nombres) < 6:
        raise ValueError("La lista debe contener al menos 6 nombres")

    # Proceso de normalización (sin modificar la original)
    nombres_normalizados = []
    nombres_unicos = set()

    for nombre in nombres:
        # Paso 1: Eliminar espacios al inicio/final
        nombre_limpio = nombre.strip()

        # Paso 2: Convertir a título
        nombre_titulo = nombre_limpio.title()

        # Paso 3: Separar nombres compuestos
        partes_nombre = nombre_titulo.split()

        for nombre_individual in partes_nombre:
            # Paso 4: Eliminar duplicados manteniendo orden
            if nombre_individual not in nombres_unicos:
                nombres_unicos.add(nombre_individual)
                nombres_normalizados.append(nombre_individual)

    return nombres_normalizados

nombres_original = [
    "  juan perez  ",
    "MARÍA GARCÍA",
    "pedro",
    "Ana María",
    "  LUIS  ",
    "Juan Perez",
    "ana maría"
]

resultado = normalizar_nombres(nombres_original)
print("Lista original:", nombres_original)
print("Resultado normalizado:", resultado)