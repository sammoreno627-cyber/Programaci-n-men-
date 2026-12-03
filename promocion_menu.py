"""Fase 5. Promoción del menú de un restaurante (precios en pesos colombianos)."""

CATEGORIA_OBJETIVO = "Ceviches"
UMBRAL = 20_000
DESCUENTO = 15  # Porcentaje

MENU = [
    ["Ceviche especial", "Ceviches", 24_000],
    ["Ceviche clásico", "Ceviches", 20_000],
    ["Ceviche pequeño", "Ceviches", 18_000],
    ["Chuleta valluna", "Platos fuertes", 24_000],
    ["Ceviche de camarón", "Ceviches", 30_000],
    ["Limonada natural", "Bebidas", 6_000],
]


def calcular_precio_final(categoria, precio_base):
    """Aplica la promoción si se cumplen ambas condiciones."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base * (100 - DESCUENTO) / 100
    return precio_base


def formato_pesos(valor):
    """Presenta miles con punto y decimales con coma."""
    entero, centavos = f"{valor:,.2f}".split(".")
    return "$" + entero.replace(",", ".") + "," + centavos


def main():
    print("Menú del restaurante | Precios en pesos colombianos")
    print(f"Promoción: {DESCUENTO}% en {CATEGORIA_OBJETIVO} por encima de {formato_pesos(UMBRAL)}.")
    print(f"{'Producto':<22} {'Precio base':>12} {'Precio final':>13}")
    for nombre, categoria, precio_base in MENU:
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<22} {formato_pesos(precio_base):>12} {formato_pesos(precio_final):>13}")


if __name__ == "__main__":
    main()
