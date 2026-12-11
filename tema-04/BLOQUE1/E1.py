nombre = input("Ingresa tu nombre: ")
ciudad = input("Ingresa la ciudad en la que resides: ")
lenguajeFav = input("Ingresa tu lenguaje de programación favortio: ")


print("Frase con print normal:")
print(nombre + " vive en " + ciudad + " y su lenguaje favorito es " + lenguajeFav+"\n")
print("Frase con f-string:")
print(f"{nombre} vive en {ciudad} y su lenguaje favorito es {lenguajeFav}")