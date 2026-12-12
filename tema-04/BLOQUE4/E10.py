talleres = ["Python", "Git", "Diseño"]
inscripciones = {
    "Python": 0,
    "Git": 0,
    "Diseño": 0
}

def pedir_talleres():
    while True:
        entrada = input("Introduce el nombre de un taller: ").strip().capitalize()
        if entrada == "Fin":
            return
        if entrada in talleres:
            inscripciones[entrada] += 1
        else:
            print("Taller no encontrado")

def mostrar_talleres():
    total = 0
    for taller, unidades in inscripciones.items():
        print(f"{taller}: {unidades}")
        total += unidades
    print(f"Inscripciones totales: {total}")

def main():
    pedir_talleres()
    mostrar_talleres()

if __name__ == "__main__":
    main()