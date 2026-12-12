def formatear_duracion(minutos: int) -> str:
    horas_totales = minutos // 60
    minutos_totales = minutos % 60
    frase = f"{horas_totales} h {minutos_totales} min"
    return frase

def main():
    try:
        minutos = int(input("Introduce los minutos totales: "))
        print(formatear_duracion(minutos))
    except ValueError:
        print("Error. Debes de introducir un número entero")

if __name__ == "__main__":
    main()