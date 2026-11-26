def leer_cantidad():
    while True:
        try:
            cantidad = int(input("Ingrese la cantidad total de artículos: "))

            if cantidad < 0:
                print("Error: la cantidad no puede ser negativa.")
            else:
                return cantidad

        except ValueError:
            print("Error: ingrese un número entero válido.")

def calcular_cajas(cantidad):
    return cantidad // 12

def calcular_sobrantes(cantidad):
    return cantidad % 12

def calcular_faltantes(sobrantes):
    if sobrantes == 0:
        return 0
    else:
        return 12 - sobrantes

def mostrar_resultado(cajas, sobrantes, faltantes):
    print("\n--- RESULTADOS ---")
    print("Cajas completas:", cajas)
    print("Artículos sin empacar:", sobrantes)

    if sobrantes == 0:
        print("No faltan artículos para completar otra caja.")
    else:
        print("Artículos faltantes para completar otra caja:", faltantes)

def main():
    cantidad = leer_cantidad()

    cajas = calcular_cajas(cantidad)
    sobrantes = calcular_sobrantes(cantidad)
    faltantes = calcular_faltantes(sobrantes)

    mostrar_resultado(cajas, sobrantes, faltantes)

main()
