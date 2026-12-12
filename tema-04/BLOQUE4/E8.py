materiales = ["rotulador", "cable USB"]

def menu():
    print("""
        MENÚ GESTIÓN
        ------------
        1. Añadir material
        2. Eliminar material
        3. Mostrar materiales
        4. Salir 
    """)

def anadir_material():
    nuevo = input("Introduce el nuevo material: ")
    if nuevo in materiales:
        print("Material no añadido, ya existente")
        return
    materiales.append(nuevo)
    print("Material añadido")

def eliminiar_material():
    material = input("Introduce el material a eliminar: ")
    if material in materiales:
        materiales.remove(material)
        print("Material eliminado")
        return
    print("No se ha encontrado el material indicado, por lo que no se pudo eliminar")

def mostrar_materiales():
    print("Materiales: "+", ".join(materiales))
    print(f"Longitud: {len(materiales)}")

def main():
    salir = False
    while not salir:
        menu()
        opcion = str(input("Selecciona una opción: "))
        match (opcion):
            case "1":
                anadir_material()
            case "2":
                eliminiar_material()
            case "3":
                mostrar_materiales()
            case "4":
                salir = True
            case _:
                print("Debes seleccionar una de las 4 opciones")

if __name__ == "__main__":
    main()