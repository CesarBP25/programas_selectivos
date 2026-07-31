# Calcular precio con descuento - con ciclo
while True:
    precio = float(input("\nPrecio original (0 para salir): "))
    if precio == 0:
        break
        
    if precio <= 100:
        descuento = 0
    elif precio <= 200:
        descuento = 0.10
    elif precio <= 500:
        descuento = 0.20
    else:
        descuento = 0.25

    precio_final = precio - (precio * descuento)
    print(f"Descuento: {descuento*100}%")
    print(f"Precio con descuento: {precio_final}")
    print(f"Te ahorraste: {precio * descuento}")
