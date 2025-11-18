import json
import socket
from tabulate import tabulate

inventario = []

def RegistrarEquipo(nombre, ip, tipo, ubicacion, estado):
    try:
        socket.inet_aton(ip)  # Valida IP
        inventario.append([nombre, ip, tipo, ubicacion, estado])
        print(f"✅ Equipo registrado: {nombre} ({ip})")
    except socket.error:
        print(f"❌ IP inválida: {ip}")

def MostrarInventario():
    print(tabulate(inventario, headers=["Equipo", "IP", "Tipo", "Ubicación", "Estado"]))

def GenerarAlertas():
    for equipo in inventario:
        if equipo[4] != "activo":
            print(f"⚠️ Alerta: {equipo[0]} está en estado {equipo[4]}")