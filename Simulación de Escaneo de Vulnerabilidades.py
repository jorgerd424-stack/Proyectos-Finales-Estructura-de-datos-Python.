import socket
import json
from tabulate import tabulate

hosts = []
vulnerabilidades = []

def RegistrarHost(host):
    try:
        socket.gethostbyname(host)
        hosts.append(host)
        print(f"✅ Host registrado: {host}")
    except socket.error:
        print(f"❌ Host inválido: {host}")

def AnalizarVulnerabilidades():
    for host in hosts:
        # Simulación de escaneo
        servicios = ["http", "ssh", "ftp"]
        for servicio in servicios:
            riesgo = "alto" if servicio == "ftp" else "bajo"
            vulnerabilidades.append([host, servicio, riesgo])

def MostrarReporte():
    print(tabulate(vulnerabilidades, headers=["Host", "Servicio", "Riesgo"]))