# Matriz del menú: [Nombre del Producto, Categoría, Precio Base]
menu = [
    ["Mini Empanadas", "Entrada", 15000],
    ["Pasta Italiana", "Plato Principal", 45000],
    ["Crema de verduras", "Sopas", 36000],
    ["Ensalada César", "Ensaladas", 40000],
    ["Brownie de chocolate", "Postres", 18000],
    ["Jugo Natural", "Bebidas", 10000]
]

# Función para calcular precio final
def calcular_precio_final(categoria, precio_base, categorias_descuento, umbral):

    if categoria in categorias_descuento and precio_base > umbral:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base

    return precio_final

categorias_descuento= ["Plato Principal", "Sopas", "Ensaladas"]

umbral = 30000

print("=== MENÚ CON PROMOCIONES ===\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categorias_descuento,
        umbral
    )

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", round(precio_final))
    