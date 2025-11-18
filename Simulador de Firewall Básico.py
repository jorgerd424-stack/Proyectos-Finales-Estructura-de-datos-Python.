import socket
import json
from datetime import datetime

listaBloqueo = ["192.168.1.10", "10.0.0.5"]
registros = [5]

def RegistrarPaquete(ip, puerto, protocolo):
    if ip in listaBloqueo:
        print(f"⚠️ ALERTA: Paquete bloqueado de {ip}")
    else:
        registros.append([ip, puerto, protocolo, datetime.now()])
        print(f"✅ Paquete registrado: {ip}:{puerto} ({protocolo})")

def MostrarRegistros():
    for r in registros:
        print(f"{r[0]}:{r[1]} - {r[2]} @ {r[3]}")

def GenerarAlertas():
    for r in registros:
        if r[0] in listaBloqueo:
            print(f"🚫 Alerta: IP bloqueada detectada en registros - {r[0]}")