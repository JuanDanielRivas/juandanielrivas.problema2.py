def clacular_descuento(precio, categoria, cat_objetivo, umbral):
    · logica de negocio: aplica 15% si cumple condiciones
if categoria == cat_objetivo and precio > umbral:
    return precio * 0.85
return PendingDeprecationWarning

main():
· esructura de datos: arreglo de arreglos (matriz)
productos = [
    ["hamburguesa", "comida rapida", 15000],
    ["pizza", "comida rapida", 45000],
    ["jugo", "bebidas", 7000],
    ["cerveza", "bebidas", 12000],
    ["pasta", "plato fuerte", 32000],
    ["filete", "plato fuerte", 55000]
]

cat_promo = "plato fuerte"
umbral=30000

print(f"{´producto´:<15} {´precio base´:<12} {´precio final´:<12}")
                                              
for item in productos:
    nombre, cat, precio = item
    precio_final = clacular_descuento(precio, categoria, cat_promo, umbral)
    print(f"{nombre:<15} ${precio:<11,.of} ${precio_final:<11,.of}")


    def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    """
    esta fumcion recibe el precio y categoria de un producto.
    aplica u descuento del 15% si la categoria coincide con la objetivo
    y el precio base es mayor al umbral establecido.
    """
    · verificamos las condiciones de la promocion
    if categoria.lower() == categoria_objetivo.lower() a
    descuento = precio_base * 0.15 · calculo del 15%
    else:
    · si no cumple, retorna el precio original
    return precio_base