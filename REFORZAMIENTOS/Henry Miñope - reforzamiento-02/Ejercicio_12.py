"""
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
