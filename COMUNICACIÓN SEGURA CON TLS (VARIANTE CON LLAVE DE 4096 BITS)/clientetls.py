import socket
import ssl
HOST = '127.0.0.1'
PORT = 4001

# Crear contexto sin verificación (ignora certificados autofirmados)
contexto = ssl._create_unverified_context()

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname=HOST
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            mensaje = 'conexión segura........\n'
            cliente.sendall(mensaje.encode('utf-8'))
            print("Mensaje enviado al servidor TLS")

except Exception as e:
    print("Error al conectar con el servidor TLS:", e)