import json
import subprocess

dispositivos = []
conexiones = []

def RegistrarDispositivo(usuario, mac, ip):
    dispositivos.append({"usuario": usuario, "mac": mac, "ip": ip})
    print(f"✅ Dispositivo registrado: {usuario} ({mac}, {ip})")

def ValidarAcceso(mac, ip):
    autorizado = any(d["mac"] == mac and d["ip"] == ip for d in dispositivos)
    if autorizado:
        conexiones.append([mac, ip])
        print("✅ Acceso autorizado.")
    else:
        print("🚫 Acceso no autorizado detectado.")
        GenerarAlertas(mac, ip)

def GenerarAlertas(mac, ip):
    print(f"⚠️ ALERTA: Dispositivo no registrado - MAC: {mac}, IP: {ip}")