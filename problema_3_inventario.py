# Fase 5 - Evaluación final
# Problema 3: Reabastecimiento de inventario
# Estudiante: Abel Ubaldo Avella Barragán

# Cada fila contiene:
# código, nombre del artículo, stock actual y stock mínimo requerido.
inventario = [
    ["A01", "Cable de red", 8, 15],
    ["A02", "Conectores RJ45", 25, 20],
    ["A03", "Rosetas de pared", 4, 10],
    ["A04", "Fuentes de poder", 6, 6],
    ["A05", "Patch cords", 3, 12]
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    return 0


print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
print("-" * 45)

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad}")