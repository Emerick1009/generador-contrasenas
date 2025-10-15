import random
import string

def generar_contraseña(longitud):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contraseña = ''.join(random.choise(caracteres) for i in range(longitud))
    return contraseña

    print ("=== Generador de Contraseñas")
    longitud = int(input("De cuantos caracteres desea su contraseña"))
    print ("tu contraseña es:", generar_contraseña(longitud))