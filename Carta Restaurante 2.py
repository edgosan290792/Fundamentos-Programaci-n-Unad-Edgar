# --------------------------------------------------------
# Nombre del estudiante: Edgar González Sanchez
# Grupo: 213022_131
# Programa: Ingeniería Electrónica
# Código Fuente: autoría propia
# --------------------------------------------------------

# --- MÓDULO (FUNCIÓN) DE CÁLCULO DE PROMOCIÓN ---
def calcular_total_factura(subtotal):
    """
    Evalúa si la compra total supera los $50.000 para aplicar un 15% de descuento.
    Retorna el total final a pagar y el valor del descuento.
    """
    if subtotal > 50000:
        descuento = subtotal * 0.15
        total_pagar = subtotal - descuento
        return total_pagar, descuento
    else:
        # Si no supera los 50.000, se paga completo
        return subtotal, 0


# --- FASE 1: INICIALIZACIÓN DE LA MATRIZ Y EL CARRITO ---
print("=== SISTEMA DE PEDIDOS Y PROMOCIONES ===")

# Matriz: [Nombre del Producto, Categoría, Precio Base]
menu_restaurante = [
    ["Hamburguesa Sencilla", "Plato Fuerte", 18000],
    ["Hamburguesa Doble", "Plato Fuerte", 25000],
    ["Pizza Familiar", "Plato Fuerte", 42000],
    ["Gaseosa 1 Litro", "Bebida", 5000],
    ["Jugo Natural", "Bebida", 7000],
    ["Brownie con Helado", "Postre", 12000]
]

# Variables para guardar lo que el cliente compra
subtotal_compra = 0
productos_comprados = []

# Imprimimos el menú visualmente
print("\n--- MENÚ DISPONIBLE ---")
for i in range(len(menu_restaurante)):
    # Usamos i+1 para que la lista empiece en 1 y no en 0
    print(f"{i + 1}. {menu_restaurante[i][0]} - ${menu_restaurante[i][2]}")


# --- FASE 2: SIMULACIÓN DE COMPRAS (EL CARRITO) ---
print("\n--- INGRESO DE PEDIDO ---")
print("¡PROMOCIÓN! 15% de descuento por compras totales superiores a $50.000")

while True:
    opcion = int(input("\nSeleccione el número del producto (Ingrese 0 para generar factura): "))
    
    if opcion == 0:
        break # Detiene el ciclo para pasar a cobrar
        
    # Validamos que la opción exista en el menú (entre 1 y 6)
    elif opcion >= 1 and opcion <= len(menu_restaurante):
        # Como los arreglos empiezan en 0, le restamos 1 a la opción del usuario
        indice = opcion - 1 
        nombre_prod = menu_restaurante[indice][0]
        precio_prod = menu_restaurante[indice][2]
        
        # Agregamos el producto a nuestra lista de compras y sumamos el precio
        productos_comprados.append(nombre_prod)
        subtotal_compra += precio_prod
        
        print(f" -> Añadido al carrito: {nombre_prod} (${precio_prod})")
        print(f" -> Subtotal actual: ${subtotal_compra}")
    else:
        print("Opción no válida. Por favor intente de nuevo con un número del menú.")


# --- FASE 3: PROCESAMIENTO MATEMÁTICO Y FACTURA ---
# Llamamos a nuestro módulo entregándole el subtotal acumulado
total_final, descuento_aplicado = calcular_total_factura(subtotal_compra)

# Imprimimos la factura de forma ordenada
print("\n==========================================")
print("             FACTURA DE COMPRA            ")
print("==========================================")
print("Productos llevados:")
# Recorremos la lista de lo que compró para imprimirlo
for prod in productos_comprados:
    print(f"- {prod}")
print("------------------------------------------")
print(f"Subtotal: ${subtotal_compra}")

if descuento_aplicado > 0:
    print(f"Descuento (15% aplicado): -${descuento_aplicado}")
else:
    print("Descuento: No aplica (la compra no superó los $50.000)")

print(f"TOTAL A PAGAR: ${total_final}")
print("==========================================")

input("\nPresiona la tecla Enter para salir...")