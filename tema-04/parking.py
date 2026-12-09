# Parking
lista_matriculas = []
diccionario_matriculas = {}

def comprobar_matricula(matricula_local: str) -> bool:
    long = len(matricula_local)
    if long != 7:
        return False
    n = matricula_local[0:4]
    print("Mostrar n: " + n)
    if not n.isdigit():
        print("Error en los numeros")
        return False
    l = matricula_local[4:7]
    if not l.isalpha():
        print("Error en las letras")
        return False
    return True
# Paso 1
matricula = input("Dame una matricula 4+3: ")
print("Matricula recibida: " + matricula)

# Paso 2
matricula = matricula.replace(" ", "").upper()
longitud = len(matricula)
print("Matricula modificada: " + matricula + " con longitud:" + str(longitud))

# Paso 3
# Troceamos la matricula
numeros = matricula[0:4]
letras = matricula[4:7]
print("Numeros: " + numeros + " y letras:" + letras)

# Comprobamos las partes
if not numeros.isdigit():
    print("Error en los numeros")
    exit()

if not letras.isalpha():
    print("Error en las letras")
    exit()

# Paso 4
while True:
    matricula = input("Dame una matricula 4+3: ").replace(" ", "").upper()
    if matricula != "FIN":
        print("Matricula recibida: " + matricula)
        if comprobar_matricula(matricula):
            print("Matricula correcta")
            if matricula in lista_matriculas:
                print("Matricula repetida")
                continue
            else:
                lista_matriculas.append(matricula)
        else:
            print("Matricula incorrecta")
            continue

        # Paso 6
        if matricula[4] in diccionario_matriculas:
            print("Carácter ya existente")
            diccionario_matriculas[matricula[4]] += 1
        else:
            print("Carácter NO existente")
            diccionario_matriculas[matricula[4]] = 1
    else:
        break

print(lista_matriculas)
print(diccionario_matriculas)