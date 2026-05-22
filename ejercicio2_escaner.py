import socket
import platform
import subprocess

def obtener_ip_local():
    """Detecta automáticamente la dirección IP activa en la máquina local."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # No requiere conexión real, sirve para identificar la interfaz de red activa
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()
    except Exception:
        ip_local = "127.0.0.1"
    finally:
        s.close()
    return ip_local

def obtener_segmento_red(ip):
    """Extrae los primeros tres octetos de la dirección IP."""
    octetos = ip.split('.')
    segmento = f"{octetos}.{octetos[1]}.{octetos[2]}"
    return segmento

def hacer_ping(ip):
    """Realiza un ping a una IP adaptando el comando al Sistema Operativo."""
    so_actual = platform.system().lower()
    
    # Ajuste de comandos según el sistema operativo
    if so_actual == "windows":
        comando = ["ping", "-n", "1", "-w", "500", ip]
    else:
        # Linux o macOS
        comando = ["ping", "-c", "1", "-W", "1", ip]
        
    try:
        # Se ejecuta el comando ocultando la salida estándar por consola
        resultado = subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return resultado.returncode == 0
    except Exception:
        return False

def escanear_red():
    print("--- INICIANDO ESCÁNER DE RED AUTOMÁTICO ---")
    ip_propia = obtener_ip_local()
    print(f"Tu IP local detectada: {ip_propia}")
    
    if ip_propia == "127.0.0.1":
        print("Error: No se ha detectado una interfaz de red externa activa.")
        return
        
    segmento = obtener_segmento_red(ip_propia)
    print(f"Segmento de red a escanear: {segmento}.1 hasta {segmento}.254\n")
    print("Escaneando red local (esto puede tomar unos minutos)...")
    
    dispositivos_activos = []
    
    # Bucle del rango .1 al .254
    for host in range(1, 255):
        ip_destino = f"{segmento}.{host}"
        
        if hacer_ping(ip_destino):
            print(f"[+] Activo: {ip_destino}")
            dispositivos_activos.append(ip_destino)
            
    # Resumen final
    print("\n" + "="*40)
    print(" RESUMEN DEL ESCANEO DE RED")
    print("="*40)
    print(f"Total de dispositivos encontrados: {len(dispositivos_activos)}")
    for ip in dispositivos_activos:
        print(f" - {ip}")
    print("="*40)

if __name__ == "__main__":
    escanear_red()