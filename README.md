01 // Descripción

┌──(devnull㉿red)-[~/port-scanner-py] └─$ cat info.sh
tool="port-scanner-py"
type="TCP Connect Scanner (Standard Library)"
concurrency="ThreadPoolExecutor"


Escáner TCP concurrente en Python sin dependencias externas, pensado para prácticas de redes, verificación de servicios y auditorías en laboratorios propios.

02 // Características

Conexión TCP con timeout: detección de puertos abiertos mediante socket y connect_ex.

Concurrencia: ejecución paralela configurable con ThreadPoolExecutor.

Interfaz CLI: parámetros para rango de puertos (-p), tiempo de espera (-t) y trabajadores (-w).

03 // Cómo se usa

Ejecuta el script desde PowerShell o terminal (en Windows 10 o Linux) indicando el objetivo y el rango de puertos:

python scanner.py 127.0.0.1 -p 1-1024


Opciones disponibles:

-p, --ports: rango de puertos (por defecto 1-1024).

-t, --timeout: tiempo de espera por conexión en segundos (por defecto 0.5).

-w, --workers: número de hilos concurrentes (por defecto 100).

Ejemplo de salida

[*] Escaneando 127.0.0.1 (puertos 1-1024)...
[+] Puerto abierto: 135/tcp
[+] Puerto abierto: 445/tcp
[*] Listo. Total abiertos: 2


04 // Cómo lo hice

Preparación del entorno: creé la carpeta port-scanner-py en el escritorio y verifiqué la instalación de Python 3.12 en PowerShell.

Núcleo de red: implementé scan_port con socket.AF_INET y SOCK_STREAM usando connect_ex dentro de un contexto with para cerrar sockets de forma limpia y capturar errores OSError.

Concurrencia y CLI: añadí argparse para recibir el host y los parámetros (-p, -t, -w), y ThreadPoolExecutor para escanear rangos en paralelo.

Validación local: probé el script contra 127.0.0.1 en el rango 1-1024 para confirmar la detección de puertos locales antes de subir scanner.py y este README.md a GitHub.

05 // Aviso Legal

Utiliza esta herramienta únicamente contra sistemas propios, máquinas virtuales o entornos con autorización explícita. El uso indebido o no autorizado en redes externas es responsabilidad exclusiva de quien ejecute el código.
