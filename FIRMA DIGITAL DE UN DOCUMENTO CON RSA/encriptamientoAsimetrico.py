import rsa
import hashlib

def llave_publica():
    with open("public_key1.pem", "rb") as f:
        return rsa.PublicKey.load_pkcs1(f.read())

def llave_privada():
    with open("private_key1.pem", "rb") as f:
        return rsa.PrivateKey.load_pkcs1(f.read())

# Obtener hash del documento
def hash_documento(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for blokes in iter(lambda: file.read(2048), b""):
            sha.update(blokes)
    return sha.digest()

# Firmar documento con llave privada
def firmar_documento(documento_path, llave_privada):
    hash_doc = hash_documento(documento_path)
    firma = rsa.sign(hash_doc, llave_privada, 'SHA-256')
    with open("firma_documento.bin", "wb") as file:
        file.write(firma)
    print("Documento firmado")

# Verificar firma con llave pública
def verificar_firma(documento_path, llave_publica):
    hash_doc = hash_documento(documento_path)
    with open("firma_documento.bin", "rb") as file:
        firma = file.read()
    try:
        rsa.verify(hash_doc, firma, llave_publica)
        print("La firma es válida. El documento no ha sido alterado.")
    except rsa.VerificationError:
        print("La firma no es válida. El documento ha sido alterado.")


if __name__ == "__main__":
    documento_path = "img.jpeg"
    private_key = llave_privada()
    public_key = llave_publica()

    while True:
        print("\n--- MENÚ ---")
        print("1) Firmar documento")
        print("2) Verificar documento")
        print("3) Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            firmar_documento(documento_path, private_key)
        elif opcion == "2":
            verificar_firma(documento_path, public_key)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida, intenta de nuevo.")
