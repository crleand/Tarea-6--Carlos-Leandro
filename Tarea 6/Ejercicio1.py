def leer_paquetes():
    paquetes = []

    for i in range(5):
        while True:
            try:
                cantidad = int(input(f"Ingrese la cantidad de paquetes del día {i + 1}: "))

                if cantidad < 0:
                    print("Error: la cantidad no puede ser negativa.")
                else:
                    paquetes.append(cantidad)
                    break

            except ValueError:
                print("Error: ingrese un número entero válido.")

    return paquetes

def calcular_total(paquetes):
    return sum(paquetes)

def buscar_mayor(paquetes):
    return max(paquetes)

def contar_dias_mayores(paquetes):
    contador = 0

    for cantidad in paquetes:
        if cantidad > 20:
            contador += 1

    return contador

def mostrar_resultados(paquetes, total, mayor, cantidad_dias):
    print("\n--- RESULTADOS ---")
    print("Vector de paquetes:", paquetes)
    print("Total de paquetes procesados:", total)
    print("Cantidad mayor registrada:", mayor)
    print("Días con más de 20 paquetes:", cantidad_dias)

def main():
    paquetes = leer_paquetes()

    total = calcular_total(paquetes)
    mayor = buscar_mayor(paquetes)
    cantidad_dias = contar_dias_mayores(paquetes)

    mostrar_resultados(paquetes, total, mayor, cantidad_dias)

main()
