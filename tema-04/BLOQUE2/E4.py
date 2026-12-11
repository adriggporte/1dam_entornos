try:
    entero = int(input("Introduce un número entero positivo: "))

    if entero < 0:
        print("Debe ser un número entero positivo")
        exit()

    multiplos = []
    for i in range(3, entero + 1, 3):
        if i % 3 == 0:
            multiplos.append(i)

    if len(multiplos) != 0:
        print("Múltiplos de 3 encontrados:")
        for i in multiplos:
            print(i)
    else:
        print("No se enconraron múltiplos de 3")
except ValueError:
    print("Debe ser un número entero positivo")
