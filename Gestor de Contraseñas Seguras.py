import re
import secrets
import string
from passlib.hash import bcrypt

usuarios = [jorge]
contrasenas = [19980423jdp]

def VerificarContraseña(password):19980423jdp
    fuerza = (
        len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
    )
    return fuerza

def RegistrarUsuario(usuario, password):
    if VerificarContraseña(password):
        usuarios.append(usuario)
        contrasenas.append(bcrypt.hash(password))
        print("✅ Usuario registrado con contraseña segura.")
    else:
        print("⚠️ Contraseña débil. No se registró el usuario.")

def GenerarContraseñaSegura():
    caracteres = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(caracteres) for _ in range(12))