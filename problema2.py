# =========================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 2 - Promoción Menú Restaurante
# Estudiante: Freedy Giovany Delgado Merchan
# =========================================================

# ---------------------------------------------------------
# MATRIZ DE PRODUCTOS
# ---------------------------------------------------------

menu = [
    ["Hamburguesa Especial", "Comida Rapida", 25000],
    ["Pizza Familiar", "Comida Rapida", 42000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Pasta Alfredo", "Italiana", 35000],
    ["Lasagna Mixta", "Italiana", 45000]
]

# VARIABLES GENERALES

categoria_objetivo = "Italiana"
umbral_precio = 30000
descuento = 0.15


# FUNCIÓN PARA CALCULAR EL PRECIO FINAL


def calcular_precio_final(categoria, precio_base):

    """
    Esta función calcula el precio final de un producto.

    Parámetros:
    categoria --> categoría del producto
    precio_base --> precio original

    Retorna:
    precio final con o sin descuento
    """

    # Validar condiciones para aplicar descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        valor_descuento = precio_base * descuento
        precio_final = precio_base - valor_descuento

    else:

        precio_final = precio_base

    return precio_final


# MOSTRAR REPORTE FINAL


print("===================================================")
print("      REPORTE DE PROMOCIONES DEL RESTAURANTE       ")
print("===================================================\n")

print("Categoría en promoción:", categoria_objetivo)
print("Descuento aplicado: 15%")
print("Precio mínimo para aplicar descuento:", umbral_precio)
print("\n===================================================\n")

# Recorrer la matriz
for producto in menu:

    # Extraer datos
    nombre_producto = producto[0]
    categoria_producto = producto[1]
    precio_base_producto = producto[2]

    # Llamar función
    precio_final_producto = calcular_precio_final(
        categoria_producto,
        precio_base_producto
    )

    # Verificar si tuvo descuento
    if precio_final_producto < precio_base_producto:
        estado_promocion = "DESCUENTO APLICADO"
    else:
        estado_promocion = "SIN DESCUENTO"

    # Mostrar resultados
    print("Producto:", nombre_producto)
    print("Categoría:", categoria_producto)
    print("Precio Base: $", precio_base_producto)
    print("Precio Final: $", round(precio_final_producto, 2))
    print("Estado:", estado_promocion)

    print("---------------------------------------------------")


# MENSAJE FINAL

print("\n===================================================")
print("        FIN DEL REPORTE DE PROMOCIONES             ")
print("===================================================")