def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    return precio_base


def main():
    # Matriz con formato: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Hamburguesa Artesanal", "Platos Fuertes", 28000],
        ["Limonada de Coco", "Bebidas", 12000],
        ["Churrasco Argentino", "Platos Fuertes", 45000],
        ["Tiramisú Clásico", "Postres", 16000],
        ["Salmón a la Parrilla", "Platos Fuertes", 52000],
        ["Aros de Cebolla", "Entradas", 18000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 30000

    print("=== REPORTE DE PROMOCIONES DEL MENÚ ===")
    print(
        f"Criterio: 15% de descuento en '{categoria_objetivo}' "
        f"mayores a ${umbral_precio:,.0f}\n"
    )
    print(f"{'Producto':<25} | {'Precio Base':<15} | {'Precio Final':<15}")
    print("-" * 60)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )
        print(f"{nombre:<25} | ${precio_base:<14,.0f} | ${precio_final:<14,.0f}")


if __name__ == "__main__":
    main()
