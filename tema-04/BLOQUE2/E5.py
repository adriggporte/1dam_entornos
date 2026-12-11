def pedirNum(mensaje):
    try:
        num = int(input(mensaje))
        if num <= 0:
            print("Debe de ser un número mayor a 0")
            return 0
        return num
    except ValueError:
        print("Debe de ser un número entero")
        return 0

def main():
    objetivo = 0
    obj_valido = False
    ahorro = 0
    contador_ingresos = 0
    while not obj_valido:
        objetivo = pedirNum("Introduce el objetivo de ahorro: ")
        if objetivo != 0:
            obj_valido = True

    while objetivo > ahorro:
        ahorro_introducido = pedirNum("Introduce el ingreso para ahorrar: ")
        if ahorro_introducido > 0:
            contador_ingresos += 1
            ahorro += ahorro_introducido
    print(f"Ahorro total: {ahorro} €")
    print(f"Se han aceptado {contador_ingresos} ingresos")

if __name__ == "__main__":
    main()