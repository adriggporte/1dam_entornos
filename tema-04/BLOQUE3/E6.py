frase = input("Introduce una frase: ")
contador_vocales = 0
contador_espacios = 0
for i in frase:
    if i.lower() in "aeiouáéíóúàèìòù":
        contador_vocales += 1
    if i.isspace():
        contador_espacios += 1
print(f"Analizando: {frase} ")
print(f"Vocales: {contador_vocales}")
print(f"Espacios: {contador_espacios}")