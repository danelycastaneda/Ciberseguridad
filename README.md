# Ciberseguridad
Repositorio de prácticas de Ciberseguridad . Incluye código en Python de hash, cifrado simétrico y asimétrico, firma digital con Flask, comunicación con sockets y TLS, y dominio con HTTPS. Cada carpeta explica qué hace el código.

# Prácticas de Ciberseguridad

**Alumno:** DANELY CASTAÑEDA GUERRERO
**Grupo:** 7A
**Profesor:** MSC.LUIS ALBERTO ESPEJO PONCE
**Institución:** INSTITUTO TECNOLÓGICO SUPERIOR DE ZACAPOAXTLA
**Fecha de entrega:** 9 de diciembre de 2026

Este repositorio reúne los programas de las prácticas de la materia. Cada proyecto
está en su propia carpeta, y en este documento se explica qué hace su código y cómo
ejecutarlo. La explicación detallada de cada práctica, con capturas y bibliografía,
está en el manual de prácticas entregado en Word.

## Contenido

| N.º | Práctica | Carpeta |
|---|---|---|
| 1 | Funciones hash (SHA-1 y SHA-256) | [practica01-hash](practica01-hash/) |
| 2 | Cifrado César | [practica02-cesar](practica02-cesar/) |
| 3 | Criptoanálisis mediante análisis de frecuencias | [practica03-frecuencias](practica03-frecuencias/) |
| 4 | Cifrado polialfabético (Vigenère) | [practica04-vigenere](practica04-vigenere/) |
| 5 | Repetición de la clave en Vigenère | [practica05-clave-repetida](practica05-clave-repetida/) |
| 6 | Cifrado simétrico AES-256 en modo CBC | [practica06-aes](practica06-aes/) |
| 7 | Cifrado de flujo ChaCha20 | [practica07-chacha20](practica07-chacha20/) |
| 8 | Generación de llaves RSA | [practica08-llaves-rsa](practica08-llaves-rsa/) |
| 9 | Firma digital de documentos con RSA (consola) | [practica09-firma-consola](practica09-firma-consola/) |
| 10 | Firma digital de documentos con RSA (Flask) | [practica10-firma-flask](practica10-firma-flask/) |
| 11 | Comunicación cliente-servidor con sockets TCP | [practica11-sockets](practica11-sockets/) |
| 12 | Comunicación segura con TLS (certificado propio) | [practica12-tls-propio](practica12-tls-propio/) |
| 13 | Comunicación segura con TLS (llave de 4096 bits) | [practica13-tls-4096](practica13-tls-4096/) |
| 14 | Sitio web seguro con TLS/HTTPS y dominio dinámico | [practica14-dominio](practica14-dominio/) |
| 15 | Ataque de fuerza bruta con Hydra (Kali → Metasploitable) | [practica15-hydra](practica15-hydra/) |

## Requisitos generales

- Python 3.10 o superior
- Bibliotecas (según el proyecto): `pip install rsa cryptography flask matplotlib`
- Git, para clonar el repositorio: `git clone https://github.com/[usuario]/[repositorio].git`
- Máquinas virtuales Kali Linux y Metasploitable (prácticas 14 y 15)

## Máquinas virtuales (no incluidas en el repositorio)

- **Kali Linux:** https://www.kali.org/get-kali/ (sección *Virtual Machines*).
  Versión utilizada: [versión].
- **Metasploitable 2:** https://sourceforge.net/projects/metasploitable/
  (también en https://information.rapid7.com/metasploitable-download.html).
- **Software de virtualización:** [VirtualBox / VMware], versión [versión].

Metasploitable 2 es intencionalmente vulnerable: úsala solo en una red aislada
(NAT o solo-anfitrión), nunca expuesta a internet.

## Llaves, certificados y credenciales

Las llaves privadas, certificados, firmas y tokens de servicios como DuckDNS no se suben
al repositorio por seguridad. Se generan o se obtienen siguiendo las instrucciones de
cada práctica.

---

## 1. Funciones hash
**Archivos:** `funcioneshash.py`, `milito.jpg`
**Qué hace:** calcula el hash SHA-1 y SHA-256 de un texto y el SHA-256 de una imagen,
con el módulo `hashlib`. Permite ver que un cambio mínimo produce un hash totalmente
distinto.
**Ejecución:** `python funcioneshash.py` (la imagen debe estar en la misma carpeta).

## 2. Cifrado César
**Archivos:** `cesar.py`
**Qué hace:** pide un mensaje y una llave numérica. Cifra sumando la llave al código
de cada carácter y descifra restándola.
**Ejecución:** `python cesar.py`

## 3. Criptoanálisis mediante análisis de frecuencias
**Archivos:** `frecuencias.py`, `[archivo .txt cifrado]`
**Qué hace:** lee un archivo de texto cifrado con César, lo limpia, cuenta cuántas
veces aparece cada letra, grafica las frecuencias e identifica la letra más repetida.
Con ella calcula las posibles llaves (suponiendo que corresponde a una "a" o a una
"e") y descifra el texto con ambas para ver cuál es legible.
**Requisitos:** `matplotlib`
**Ejecución:** `python frecuencias.py` y escribir el nombre del archivo cifrado.

## 4. Cifrado polialfabético (Vigenère)
**Archivos:** `polialfabetico.py`
**Qué hace:** menú de consola con las opciones encriptar, desencriptar y salir. Cifra
cada letra con un desplazamiento distinto, según la letra de la clave que se repite.
**Ejecución:** `python polialfabetico.py`

## 5. Repetición de la clave en Vigenère
**Archivos:** `pruebas.py`
**Qué hace:** compara tres formas de repetir una clave hasta igualar la longitud del
mensaje y muestra que solo una (sumar 1 a las repeticiones y recortar) da la longitud
exacta. Es la que usa el programa de Vigenère.
**Ejecución:** `python pruebas.py`

## 6. Cifrado simétrico AES-256 en modo CBC
**Archivos:** `simetricoaes.py`
**Qué hace:** cifra y descifra un mensaje con AES-256 en modo CBC, con relleno
ANSI X9.23 y llave e IV aleatorios.
**Requisitos:** `cryptography`
**Ejecución:** `python simetricoaes.py`

## 7. Cifrado de flujo ChaCha20
**Archivos:** `simetricochacha.py`
**Qué hace:** cifra y descifra un mensaje con ChaCha20, con llave de 256 bits y nonce
aleatorios. Al ser cifrado de flujo no necesita relleno.
**Requisitos:** `cryptography`
**Ejecución:** `python simetricochacha.py`

## 8. Generación de llaves RSA
**Archivos:** `llaves.py`
**Qué hace:** genera un par de llaves RSA de 2048 bits y las guarda como
`public_key1.pem` y `private_key1.pem`.
**Requisitos:** `rsa`
**Ejecución:** `python llaves.py`

## 9. Firma digital de documentos con RSA (consola)
**Archivos:** `encriptamientoAsimetrico.py`, `llaves.py`, `img.jpeg`
**Qué hace:** menú para firmar y verificar `img.jpeg`. Calcula su hash SHA-256, lo
firma con la llave privada y guarda la firma en `firma_documento.bin`. Al verificar,
comprueba con la llave pública si el archivo fue alterado.
**Requisitos:** `rsa`
**Ejecución:** `python llaves.py` (una sola vez), luego `python encriptamientoAsimetrico.py`

## 10. Firma digital de documentos con RSA (Flask)
**Archivos:** `app.py`, `llaves.py`, `templates/index.html`
**Qué hace:** aplicación web en la que se sube un archivo y, con dos botones, se firma
con la llave privada o se verifica con la pública. Muestra si el documento fue alterado.
**Requisitos:** `flask`, `rsa`
**Ejecución:** `python llaves.py`, luego `python app.py` y abrir http://127.0.0.1:5000

## 11. Comunicación cliente-servidor con sockets TCP
**Archivos:** `servidor.py`, `cliente.py`
**Qué hace:** el servidor escucha en el puerto 5000 y el cliente se conecta y le envía
un mensaje en texto plano (sin cifrar).
**Ejecución:** cambiar la IP en ambos archivos a la del servidor, ejecutar primero
`python servidor.py` y luego `python cliente.py`.

## 12. Comunicación segura con TLS (certificado propio)
**Archivos:** `certificadopropio.py`, `servidorcertpropio.py`, `clientecertpropio.py`
**Qué hace:** `certificadopropio.py` genera llaves RSA y un certificado autofirmado con
la IP del servidor; el servidor TLS lo usa para recibir una conexión cifrada y el
cliente se conecta y le envía un mensaje.
**Requisitos:** `cryptography`
**Ejecución:** ejecutar en orden `certificadopropio.py`, `servidorcertpropio.py` y
`clientecertpropio.py`.

## 13. Comunicación segura con TLS (llave de 4096 bits)
**Archivos:** `generar_cert.py`, `servidortls.py`, `clientetls.py`
**Qué hace:** `generar_cert.py` crea una llave RSA de 4096 bits y un certificado
autofirmado (`llave.key` y `certificado.crt`); el servidor TLS escucha en el puerto 4001
y el cliente le envía un mensaje cifrado, sin verificar el certificado.
**Requisitos:** `cryptography`
**Ejecución:** ejecutar en orden `generar_cert.py`, `servidortls.py` y `clientetls.py`
(con la misma IP en servidor y cliente).

## 14. Sitio web seguro con TLS/HTTPS y dominio dinámico
**Archivos:** `index.html`
**Qué hace:** publica una página web accesible por HTTPS en el dominio
`dcgciber.duckdns.org`. El subdominio se registró en DuckDNS y se asoció a la IP pública
del servidor (Ubuntu en máquina virtual). Con Apache y Certbot se instaló un certificado
de Let's Encrypt para cifrar la comunicación entre el navegador y el servidor.
**Pasos:**
1. Registrar el subdominio en DuckDNS y asociarlo a la IP pública.
2. Abrir los puertos 80 y 443 hacia la máquina virtual.
3. Instalar Apache y Certbot, habilitar los módulos `ssl` y `rewrite`:
   `sudo apt install -y apache2 certbot python3-certbot-apache` y `sudo a2enmod ssl rewrite`.
4. Solicitar el certificado: `sudo certbot --apache -d dcgciber.duckdns.org`.
5. Colocar la página en `/var/www/html/index.html`.
6. Comprobar en el navegador que `https://dcgciber.duckdns.org` carga con candado.

## 15. Ataque de fuerza bruta con Hydra (Kali → Metasploitable)
**Archivos:** `usuarios.txt`, `passwords.txt`
**Qué hace:** desde Kali Linux se identifica la IP de una máquina Metasploitable con
`arp-scan`, se escanean sus puertos con Nmap y se usa Hydra para probar combinaciones de
usuario y contraseña contra el servicio SSH hasta encontrar una válida.
**Requisitos:** Kali Linux y Metasploitable en la misma red aislada (Host-Only o NAT Network)
**Pasos:**
1. Identificar la IP de Metasploitable: `ip a` y `sudo arp-scan --localnet`.
2. Escanear puertos: `nmap -sV -p 21,22 [IP_METASPLOITABLE]`.
3. Crear las listas de usuarios y contraseñas.
4. Ejecutar el ataque: `hydra -L usuarios.txt -P passwords.txt -t 4 -V ssh://[IP_METASPLOITABLE]`.

**Nota de seguridad:** esta técnica solo debe usarse en entornos propios y aislados con
fines educativos. Usarla contra sistemas sin autorización es ilegal.

---

*Los programas se hicieron con fines educativos.*
