try:
    edad = int(input("Introduce la edad: "))
    if (edad < 12):
        precio = 4
    elif (edad < 18):
        precio = 6
    else:
        precio = 9
    print(f"Precio final: {precio}")
except ValueError:
    print("Error. Introduce un valor numérico")