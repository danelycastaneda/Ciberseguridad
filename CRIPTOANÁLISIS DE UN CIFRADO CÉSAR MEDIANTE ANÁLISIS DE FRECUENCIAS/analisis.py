import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo): 
    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.read()

    contenido_limpio = contenido.lower()
    contenido_limpio = contenido_limpio.replace("\n"," ")
    contenido_limpio = contenido_limpio.replace("\t"," ")
    contenido_limpio = contenido_limpio.replace("é","e")
    contenido_limpio = contenido_limpio.replace("á","a")
    contenido_limpio = contenido_limpio.replace("í","i")
    contenido_limpio = contenido_limpio.replace("ó","o")
    contenido_limpio = contenido_limpio.replace("ú","u")
    contenido_limpio = contenido_limpio.replace("&"," ")
    contenido_limpio = contenido_limpio.replace("#"," ")
    return contenido_limpio


def contar_letras(contenido_limpio):
    diccionario = {}
    if contenido_limpio is None:
        return None

    for letra in contenido_limpio:
        if letra.isalpha():  
            if letra in diccionario:
                diccionario[letra] += 1
            else:
                diccionario[letra] = 1
    return diccionario


def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return
    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel('Letras')
    plt.ylabel('Frecuencia')
    plt.title('Frecuencia de letras en el archivo')
    plt.show()


def identifica_moda(frecuencias):
    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda


def desencriptar_cesar(texto, llave):
    resultado = ""
    
    for caracter in texto:
        if caracter.isalpha():
            desplazado = ord(caracter) - ord('a')
            desplazado = (desplazado + llave) % 26
            resultado += chr(desplazado + ord('a'))
        else:
            resultado += caracter
    
    return resultado



if __name__ == "__main__":
    nombre_archivo = input("Ingresa el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)

    frecuencias = contar_letras(archivo)
    print("\nFrecuencia de letras:\n", frecuencias)

    graficar_frecuencias(frecuencias)

    moda = identifica_moda(frecuencias)
    print("\nLetra(s) con mayor frecuencia:", moda)

    for letra_moda in moda:
        ascii_moda = ord(letra_moda)

        ascii_a = ord('a')
        ascii_e = ord('e')

        llave_a = ascii_a - ascii_moda
        llave_e = ascii_e - ascii_moda

        print(f"\n--- Análisis con letra moda '{letra_moda}' ---")
        print("ASCII moda:", ascii_moda)
        print("Posible llave usando 'a':", llave_a)
        print("Posible llave usando 'e':", llave_e)

    
        texto_descifrado_a = desencriptar_cesar(archivo, llave_a)
        texto_descifrado_e = desencriptar_cesar(archivo, llave_e)

        print("\nTexto desencriptado (asumiendo que era 'a'):\n")
        print(texto_descifrado_a)

        print("\nTexto desencriptado (asumiendo que era 'e'):\n")
        print(texto_descifrado_e)

        