import hashlib

texto = "Prueba de hash"
hash_fijo = hashlib.sha1(texto.encode('utf-8')).hexdigest()
print("Texto original:", texto)
print("Hash SHA-1:", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode('utf-8')).hexdigest()
print("Hash SHA-256:", hash_fijo2)

with open("milito.jpg", "rb") as file:
    milo = file.read()
    hash_milo = hashlib.sha256(milo).hexdigest()
    file.close()
print("Hash SHA-256 de milito.jpg:", hash_milo)