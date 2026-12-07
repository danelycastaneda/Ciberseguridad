mensaje = "hola la carlita me cae muy mal jajaj"
clave = "perro"

print(len(mensaje))
print(len(clave))     
print(len(clave * len(mensaje)))      
clave_repetida = clave * (len(mensaje) // len(clave))
print(clave_repetida, len(clave_repetida)) 
clave_repetida = (clave * (len(mensaje) // len(clave) + 1))[:len(mensaje)]
print(clave_repetida, len(clave_repetida)) 