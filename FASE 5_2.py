# Matriz del menú: [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa Clásica", "Comida Rápida", 12.50],
    ["Pizza Familiar", "Comida Rápida", 18.00],
    ["Ensalada César", "Saludable", 10.00],
    ["Salmón Grillado", "Mariscos", 25.00],
    ["Pasta Alfredo", "Italiana", 16.50],
    ["Tacos Mexicanos", "Mexicana", 14.00]
]

# Configuración de la promoción
categoria_objetivo = "Comida Rápida"
umbral_precio = 15.00
descuento = 0.15


# Módulo para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base - (precio_base * descuento)
    else:
        return precio_base


# Mostrar resultados
print("=== MENÚ CON PROMOCIONES ===\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:.2f}")
    print(f"Precio Final: ${precio_final:.2f}")
    print("-" * 35)
