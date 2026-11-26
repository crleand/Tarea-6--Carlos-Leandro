def leer_espacios():
    matriz = []

    for fila in range(2):
        fila_actual = []

        for columna in range(3):
            while True:
                try:
                    valor = int(
                   input( f"Ingrese valor para [{fila}][{columna}] (0=Disponible, 1=Ocupado): "    )  )

                    if valor == 0 or valor == 1:
                        fila_actual.append(valor)
                        break
                    else:
                        print("Error: solamente se permiten valores 0 o 1.")

                except ValueError:
                    print("Error: ingrese un número válido.")

        matriz.append(fila_actual)

    return matriz

def mostrar_matriz(matriz):
    print("\nMATRIZ DE ESPACIOS")

    for fila in matriz:
        for valor in fila:
            print(valor, end=" ")
        print()

def contar_ocupados(matriz):
    ocupados = 0

    for fila in matriz:
        ocupados += fila.count(1)

    return ocupados

def contar_disponibles(matriz):
    disponibles = 0

    for fila in matriz:
        disponibles += fila.count(0)

    return disponibles

def ocupados_por_fila(matriz):
    resultado = []

    for fila in matriz:
        resultado.append(fila.count(1))

    return resultado

def main():
    matriz = leer_espacios()

    mostrar_matriz(matriz)

    ocupados = contar_ocupados(matriz)
    disponibles = contar_disponibles(matriz)
    por_fila = ocupados_por_fila(matriz)

    print("\nRESULTADOS")
    print("Espacios ocupados:", ocupados)
    print("Espacios disponibles:", disponibles)

    for i in range(len(por_fila)):
        print(f"Ocupados en fila {i + 1}: {por_fila[i]}")

main()
