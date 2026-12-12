inventario = {
    "rotulador": 4,
    "cable USB": 2
}

def menu():
    print("""
        MENÚ GESTIÓN
        ------------
        1. Registrar unidades
        2. Consultar unidades
        3. Dar de baja un material
        4. Mostrar inventario
        5. Salir 
    """)

def registrar_unidades():
    material = input("Introduce el material: ")
    try:
        unidades = int(input("Introduce las unidades: "))
        if not unidades>= 0:
            print("Debe de ser un número entero positivo")
            return
        if material in inventario:
            inventario[material] += unidades
        else:
            inventario[material] = unidades

    except ValueError:
        print("Debe de ser un número entero positivo")

def consultar_unidades():
    material = input("Introduce el material: ")
    if material not in inventario:
        print("Material no encontrado")
        return
    print(f"Material: {material}")
    print(f"Unidades: {inventario[material]}")

def eliminar_material():
    material = input("Introduce el material: ")
    if material in inventario:
        inventario.pop(material)
        return
    print("Material no encontrado")

def mostrar_inventario():
    total = 0
    for material, unidades in inventario.items():
        print(f"Material: {material}")
        print(f"Unidades: {unidades}")
        total += unidades
    print(f"\nUnidades totales: {total}")


def main():
    salir = False
    while not salir:
        menu()
        opcion = str(input("Selecciona una opción: "))
        match (opcion):
            case "1":
                registrar_unidades()
            case "2":
                consultar_unidades()
            case "3":
                eliminar_material()
            case "4":
                mostrar_inventario()
            case "5":
                salir = True
            case _:
                print("Debes seleccionar una de las 4 opciones")

if __name__ == "__main__":
    main()