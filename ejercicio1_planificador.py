import psutil
import platform

def obtener_recursos_sistema():
    """Obtiene los recursos actuales de hardware del sistema."""
    # Memoria RAM en GB
    ram_total = round(psutil.virtual_memory().total / (1024 ** 3), 2)
    
    # Espacio en disco principal en GB
    disco_total = round(psutil.disk_usage('/').total / (1024 ** 3), 2)
    
    # Número de núcleos de la CPU
    cpu_nucleos = psutil.cpu_count(logical=False)
    
    return {
        "RAM": ram_total,
        "Disco": disco_total,
        "CPU": cpu_nucleos
    }

def obtener_requisitos_so():
    """Define los requisitos mínimos reales de los sistemas operativos."""
    return {
        "Windows 10": {
            "RAM": 2.0,       # 2 GB para 64 bits
            "Disco": 32.0,    # 32 GB de espacio
            "CPU": 1          # 1 núcleo a 1 GHz mínimo
        },
        "Ubuntu 24.04 LTS": {
            "RAM": 4.0,       # 4 GB recomendados/mínimos para entorno gráfico
            "Disco": 25.0,    # 25 GB de espacio
            "CPU": 2          # Procesador de doble núcleo
        }
    }

def generar_informe(so_seleccionado, recursos, requisitos):
    """Compara los recursos y genera el informe técnico final."""
    req = requisitos[so_seleccionado]
    viable = True
    
    print("\n" + "="*45)
    print(f" INFORME DE VIABILIDAD: {so_seleccionado.upper()}")
    print("="*45)
    
    # Validación de RAM
    ram_ok = recursos["RAM"] >= req["RAM"]
    status_ram = "COMPLE" if ram_ok else "NO CUMPLE"
    if not ram_ok: viable = False
    print(f"• Memoria RAM:")
    print(f"  Requerida: {req['RAM']} GB | Disponible: {recursos['RAM']} GB -> [{status_ram}]")
    
    # Validación de Disco
    disco_ok = recursos["Disco"] >= req["Disco"]
    status_disco = "COMPLE" if disco_ok else "NO CUMPLE"
    if not disco_ok: viable = False
    print(f"• Espacio en Disco:")
    print(f"  Requerido: {req['Disco']} GB | Disponible: {recursos['Disco']} GB -> [{status_disco}]")
    
    # Validación de CPU
    cpu_ok = recursos["CPU"] >= req["CPU"]
    status_cpu = "COMPLE" if cpu_ok else "NO CUMPLE"
    if not cpu_ok: viable = False
    print(f"• Núcleos de CPU:")
    print(f"  Requeridos: {req['CPU']} | Disponibles: {recursos['CPU']} -> [{status_cpu}]")
    
    print("-"*45)
    if viable:
        print(" CONCLUSIÓN: La instalación es VIABLE.")
    else:
        print(" CONCLUSIÓN: La instalación NO es viable. Hardware insuficiente.")
    print("="*45)

def ejecutar_planificador():
    print("--- PLANIFICADOR DE INSTALACIÓN DE SO ---")
    requisitos_so = obtener_requisitos_so()
    
    # Selección de SO
    print("Sistemas Operativos disponibles:")
    opciones = list(requisitos_so.keys())
    for i, so in enumerate(opciones, 1):
        print(f"{i}. {so}")
        
    try:
        seleccion = int(input("\nSeleccione el número del SO a evaluar: "))
        if seleccion < 1 or seleccion > len(opciones):
            print("Selección inválida.")
            return
    except ValueError:
        print("Por favor, introduzca un número válido.")
        return
        
    so_elegido = opciones[seleccion - 1]
    recursos_actuales = obtener_recursos_sistema()
    generar_informe(so_elegido, recursos_actuales, requisitos_so)

if __name__ == "__main__":
    ejecutar_planificador()