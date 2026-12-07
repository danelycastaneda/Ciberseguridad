import os
import hashlib
import rsa
from flask import Flask, render_template, request

app = Flask(__name__)

# Cargar llaves
def llave_publica():
    with open("public_key1.pem", "rb") as f:
        return rsa.PublicKey.load_pkcs1(f.read())

def llave_privada():
    with open("private_key1.pem", "rb") as f:
        return rsa.PrivateKey.load_pkcs1(f.read())

# Calcular hash del contenido en memoria
def hash_contenido(contenido_bytes):
    sha = hashlib.sha256()
    sha.update(contenido_bytes)
    return sha.digest()

@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = None

    if request.method == "POST":
        # Verificar si se subió un archivo
        if "archivo" not in request.files or request.files["archivo"].filename == "":
            mensaje = "Por favor, selecciona un archivo primero."
            return render_template("index.html", mensaje=mensaje)

        archivo = request.files["archivo"]
        contenido = archivo.read()
        accion = request.form.get("accion")

        if accion == "firmar":
            # Proceso de firma
            priv_key = llave_privada()
            hash_doc = hash_contenido(contenido)
            firma = rsa.sign(hash_doc, priv_key, "SHA-256")

            # Guardar la firma generada
            with open("firma_documento.bin", "wb") as f:
                f.write(firma)

            mensaje = f"Éxito: El archivo '{archivo.filename}' ha sido firmado y se generó 'firma_documento.bin'."

        elif accion == "verificar":
            # Proceso de verificación
            pub_key = llave_publica()
            hash_doc = hash_contenido(contenido)

            if not os.path.exists("firma_documento.bin"):
                mensaje = "Error: No existe el archivo 'firma_documento.bin' para verificar."
            else:
                with open("firma_documento.bin", "rb") as f:
                    firma = f.read()

                try:
                    rsa.verify(hash_doc, firma, pub_key)
                    mensaje = "Resultado: La firma es VÁLIDA. El documento no ha sido alterado."
                except rsa.VerificationError:
                    mensaje = "Resultado: La firma NO ES VÁLIDA. El documento ha sido alterado."

    return render_template("index.html", mensaje=mensaje)

if __name__ == "__main__":
    app.run(debug=True)