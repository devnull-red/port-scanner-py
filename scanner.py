import argparse
import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(host: str, port: int, timeout: float) -> int | None:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                return port
    except OSError:
        pass
    return None

def main():
    parser = argparse.ArgumentParser(description="Escáner TCP básico para laboratorios propios.")
    parser.add_argument("host", help="IP o dominio (ej. 127.0.0.1)")
    parser.add_argument("-p", "--ports", default="1-1024", help="Rango de puertos (ej. 1-1024)")
    parser.add_argument("-t", "--timeout", type=float, default=0.5, help="Timeout en segundos")
    parser.add_argument("-w", "--workers", type=int, default=100, help="Hilos concurrentes")
    args = parser.parse_args()

    start_p, end_p = map(int, args.ports.split("-"))
    print(f"[*] Escaneando {args.host} (puertos {start_p}-{end_p})...")

    open_ports = []
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(scan_port, args.host, p, args.timeout) for p in range(start_p, end_p + 1)]
        for f in futures:
            res = f.result()
            if res is not None:
                print(f"[+] Puerto abierto: {res}/tcp")
                open_ports.append(res)

    print(f"[*] Listo. Total abiertos: {len(open_ports)}")

if __name__ == "__main__":
    main()