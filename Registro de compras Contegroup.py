# Datos iniciales con códigos
clientes = [
    ("C001", "Calzados Ramirez"),
    ("C002", "Agroindustria Norte"),
    ("C003", "Colorcentro"),
    ("C004", "EvaPeru"),
    ("C005", "Reinplast")
]

productos = [
    ("P001", "Caucho natural", 10.76),
    ("P002", "Caucho sintético", 8.90),
    ("P003", "Pigmentos", 56.50),
    ("P004", "Resinas", 78.40),
    ("P005", "Parihuelas", 36.30)
]

# Funciones para mostrar listas con número y código
def mostrar_clientes(lista):
    for i in range(len(lista)):
        codigo_cliente, nombre_cliente = lista[i]
        print(f"{i+1}. {codigo_cliente} - {nombre_cliente}")

def mostrar_productos(lista):
    for i in range(len(lista)):
        codigo_producto, nombre_producto, precio_producto = lista[i]
        print(f"{i+1}. {codigo_producto} - {nombre_producto} (Precio: S/{precio_producto})")

# Registro global de transacciones
transacciones = []

# Flujo principal: registrar varias compras
while True:
    print("\nSeleccione un cliente:")
    mostrar_clientes(clientes)
    posicion_cliente = int(input("Ingrese el número del cliente: ")) - 1
    codigo_cliente, nombre_cliente = clientes[posicion_cliente]

    registro = []
    contador = 0

    while True:
        print("\nSeleccione un producto:")
        mostrar_productos(productos)
        posicion_producto = int(input("Ingrese el número del producto: ")) - 1
        
        if posicion_producto >= 0 and posicion_producto < len(productos):
            codigo_producto, nombre_producto, precio_producto = productos[posicion_producto]
            cantidad_producto = float(input(f"Ingrese la cantidad de {nombre_producto}: "))
            subtotal_producto = round(cantidad_producto * precio_producto, 2)
            contador += 1
            registro.append([codigo_producto, nombre_producto, round(cantidad_producto, 2), precio_producto, subtotal_producto])
            # Guardamos también en transacciones globales
            transacciones.append([codigo_cliente, nombre_cliente, codigo_producto, nombre_producto, round(cantidad_producto,2), subtotal_producto])
        else:
            print("Producto inválido.")
        
        otro_producto = input("¿Desea agregar otro producto para este cliente? (s/n): ").lower()
        if otro_producto != "s":
            break

    # Reporte por cliente
    print("\n== REPORTE FINAL DE COMPRAS ===")
    print("============================================================")
    print(f"Cliente: {codigo_cliente} - {nombre_cliente}")
    print("------------------------------------------------------------")
    print("Código | Producto           | Cantidad | P. Unitario | Subtotal")
    print("------------------------------------------------------------")

    total_cliente = 0
    for i in range(len(registro)):
        codigo_producto, nombre_producto, cantidad_producto, precio_producto, subtotal_producto = registro[i]
        total_cliente += subtotal_producto
        print(f"{codigo_producto:<6} | {nombre_producto:<18} | {cantidad_producto:<7} | S/{round(precio_producto,2):<10} | S/{round(subtotal_producto,2):<10}")

    print("------------------------------------------------------------")
    print(f"TOTAL A PAGAR:                              S/{round(total_cliente,2)}")
    print("============================================================")
    print(f"Productos registrados: {contador}")

    otro_cliente = input("\n¿Desea registrar compras para otro cliente? (s/n): ").lower()
    if otro_cliente != "s":
        break

# =========================
# REPORTE GENERAL DE TRANSACCIONES
# =========================
print("\n== REPORTE GENERAL DE TRANSACCIONES ==")

ventas_por_producto = {}
ventas_por_cliente = {}
monto_total_general = 0

# Usamos for i in range y len para recorrer transacciones
for i in range(len(transacciones)):
    codigo_cliente, nombre_cliente, codigo_producto, nombre_producto, cantidad_producto, subtotal_producto = transacciones[i]
    
    # Acumulamos ventas por producto
    if nombre_producto in ventas_por_producto:
        ventas_por_producto[nombre_producto] += cantidad_producto
    else:
        ventas_por_producto[nombre_producto] = cantidad_producto
    
    # Acumulamos compras por cliente
    if nombre_cliente in ventas_por_cliente:
        ventas_por_cliente[nombre_cliente] += subtotal_producto
    else:
        ventas_por_cliente[nombre_cliente] = subtotal_producto
    
    # Acumulamos monto total general
    monto_total_general += subtotal_producto

# Producto más vendido y menos vendido
producto_mas_vendido = None
cantidad_mas_vendida = 0
producto_menos_vendido = None
cantidad_menos_vendida = None

for nombre_producto in ventas_por_producto:
    if ventas_por_producto[nombre_producto] > cantidad_mas_vendida:
        producto_mas_vendido = nombre_producto
        cantidad_mas_vendida = ventas_por_producto[nombre_producto]
    if cantidad_menos_vendida is None or ventas_por_producto[nombre_producto] < cantidad_menos_vendida:
        producto_menos_vendido = nombre_producto
        cantidad_menos_vendida = ventas_por_producto[nombre_producto]

# Cliente que más compró y menos compró
cliente_mas_compro = None
monto_mas_compro = 0
cliente_menos_compro = None
monto_menos_compro = None

for nombre_cliente in ventas_por_cliente:
    if ventas_por_cliente[nombre_cliente] > monto_mas_compro:
        cliente_mas_compro = nombre_cliente
        monto_mas_compro = ventas_por_cliente[nombre_cliente]
    if monto_menos_compro is None or ventas_por_cliente[nombre_cliente] < monto_menos_compro:
        cliente_menos_compro = nombre_cliente
        monto_menos_compro = ventas_por_cliente[nombre_cliente]

print(f"Producto más vendido: {producto_mas_vendido} (Cantidad: {cantidad_mas_vendida})")
print(f"Producto menos vendido: {producto_menos_vendido} (Cantidad: {cantidad_menos_vendida})")
print(f"Cliente que más compró: {cliente_mas_compro} (Monto: S/{round(monto_mas_compro,2)})")
print(f"Cliente que menos compró: {cliente_menos_compro} (Monto: S/{round(monto_menos_compro,2)})")
print(f"Monto total de compras de todos los clientes: S/{round(monto_total_general,2)}")