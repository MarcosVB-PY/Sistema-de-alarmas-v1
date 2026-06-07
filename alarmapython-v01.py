intentos = 0
intentos_restantes = 3 - intentos

def verif(contraseña, respuesta):
    return respuesta == contraseña

while intentos_restantes > 0:
    respuesta = input("contraseña:")
    resultado = verif("Marcos123", respuesta)
    if resultado == True:
        print("Contraseña correcta!\niniciando el sistema...")
        break
    else:
        intentos += 1
        intentos_restantes -= 1
        print(f"vas {intentos} intentos solo te queda/n {intentos_restantes}")
        if intentos == 3:
            print("¡ALERTA! Intento de hackeo...")
            exit() 
print("sistema iniciado con exito")















