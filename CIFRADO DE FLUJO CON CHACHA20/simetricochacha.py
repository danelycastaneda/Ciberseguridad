import os 
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chaca=os.urandom(32)  
nonce_chaca=os.urandom(16)  
data="Mensaje a encriptar"
data2=data.encode("utf-8")  

chiper_chaca = Cipher(algorithms.ChaCha20(key_chaca, nonce_chaca), mode=None) 
encriptador_chacha=chiper_chaca.encryptor()  
cifrado_chaca = encriptador_chacha.update(data2)+encriptador_chacha.finalize()  
desencriptador_chacha = chiper_chaca.decryptor()
descifrado_chaca = desencriptador_chacha.update(cifrado_chaca) + desencriptador_chacha.finalize()  

print("Llave:", key_chaca)
print("Cifrado:", cifrado_chaca)
print("Descifrado:", descifrado_chaca.decode("utf-8"))  


