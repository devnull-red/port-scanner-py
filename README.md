<div align="center">

<!-- Banner animado -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:050507,50:66000c,100:ff2442&height=165&section=header&text=port-scanner-py&fontSize=54&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=TCP%20Concurrent%20Scanner%20%E2%80%A2%20Python%20%E2%80%A2%20CLI%20%E2%80%A2%20Lab%20Use&descAlignY=62&descSize=17" width="100%" alt="port-scanner-py banner"/>

<!-- Dragón rojo -->
<img src="https://devnull-red.github.io/assets/kali-dragon.png" width="120" alt="Kali Dragon Red"/>

<br/>

<!-- Badges -->
<p>
  <a href="https://devnull-red.github.io">
    <img src="https://img.shields.io/badge/Portfolio-devnull--red.github.io-ff2442?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio"/>
  </a>
  <a href="https://github.com/devnull-red">
    <img src="https://img.shields.io/badge/Author-devnull--red-050507?style=for-the-badge&logo=github&logoColor=ff2442" alt="Author"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.12+-050507?style=for-the-badge&logo=python&logoColor=ff2442" alt="Python"/>
  <img src="https://img.shields.io/badge/Scope-Authorized%20Labs-050507?style=for-the-badge&labelColor=ff2442" alt="Scope"/>
</p>

</div>

---

## `01 //` Descripción

```zsh
┌──(devnull㉿red)-[~/port-scanner-py] └─$ cat info.sh
tool="port-scanner-py"
type="TCP Connect Scanner (Standard Library)"
concurrency="ThreadPoolExecutor"
```

Escáner TCP concurrente en Python sin dependencias externas, pensado para prácticas de redes, verificación de servicios y auditorías en laboratorios propios.

---

## `02 //` Características

- **Conexión TCP con timeout:** detección de puertos abiertos mediante `socket` y `connect_ex`.
- **Concurrencia:** ejecución paralela configurable con `ThreadPoolExecutor`.
- **Interfaz CLI:** parámetros para rango de puertos (`-p`), tiempo de espera (`-t`) y trabajadores (`-w`).

---

## `03 //` Cómo se usa

Ejecuta el script desde PowerShell o terminal (en Windows 10 o Linux) indicando el objetivo y el rango de puertos:

```powershell
python scanner.py 127.0.0.1 -p 1-1024
```

Opciones disponibles:
- `-p`, `--ports`: rango de puertos (por defecto `1-1024`).
- `-t`, `--timeout`: tiempo de espera por conexión en segundos (por defecto `0.5`).
- `-w`, `--workers`: número de hilos concurrentes (por defecto `100`).

### Ejemplo de salida

```text
[*] Escaneando 127.0.0.1 (puertos 1-1024)...
[+] Puerto abierto: 135/tcp
[+] Puerto abierto: 445/tcp
[*] Listo. Total abiertos: 2
```

---

## `04 //` Cómo lo hice

1. **Preparación del entorno:** creé la carpeta `port-scanner-py` en el escritorio y verifiqué la instalación de Python 3.12 en PowerShell.
2. **Núcleo de red:** implementé `scan_port` con `socket.AF_INET` y `SOCK_STREAM` usando `connect_ex` dentro de un contexto `with` para cerrar sockets de forma limpia y capturar errores `OSError`.
3. **Concurrencia y CLI:** añadí `argparse` para recibir el host y los parámetros (`-p`, `-t`, `-w`), y `ThreadPoolExecutor` para escanear rangos en paralelo.
4. **Validación local:** probé el script contra `127.0.0.1` en el rango `1-1024` para confirmar la detección de puertos locales antes de subir `scanner.py` y este `README.md` a GitHub.

---

## `05 //` Aviso Legal

Utiliza esta herramienta únicamente contra sistemas propios, máquinas virtuales o entornos con autorización explícita. El uso indebido o no autorizado en redes externas es responsabilidad exclusiva de quien ejecute el código.

---

<!-- Footer animado -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ff2442,50:66000c,100:050507&height=95&section=footer" width="100%" alt="Footer"/>