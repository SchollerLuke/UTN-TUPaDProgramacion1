usuario_correcto="alumno"
clave_correcta="python123"
acceso=False
opcion=0

# Declaro todas las constantes y variables que requieran un valor inicial

for i in range(1,4):
    print(f"Intento {i}/3")
    user=input("Ingrese nombre de usuario: ")
    clave=input("Ingrese clave: ")
    if user == usuario_correcto and clave == clave_correcta:
        acceso=True
        break
    else: print("Usuario o clave incorrectos")

# Uso el bucle for para limitar los intentos a 3
# Si coinciden el usuario y la contraseña entonces da acceso al sistema

if acceso == True:
    while opcion != 4:
        print("1) Estado 2) Cambiar clave 3) Mensaje motivacional 4) Salir")
        while True:
            opcion=input("Opcion: ")
            if opcion.isdigit() and int(opcion) >= 1 and int(opcion) <= 4: break
            else: print("Error: la opción ingresada no es válida")
        opcion=int(opcion)
        # Compruebo el número ingresado para el menú, si cumple con isdigit() y es un número entre 1 y 4
        if opcion == 4: continue
        elif opcion == 1: print("Inscripto")
        elif opcion == 3: print("Eres increible y puedes conseguir todo lo que te propongas")
        # Para mantener un orden primero decido poner las tres opciones que dan la salida mas corta
        else:
            while True:
                clave_nueva=input("Ingrese una clave nueva: ")
                if len(clave_nueva) >= 6: break
                else: print("Error: mínimo 6 caracteres")
            while True:
                clave_confirmacion=input("Ingrese la clave nuevamente: ")
                if clave_nueva == clave_confirmacion: break
                else: print("Error: la clave nueva y su confimación no coinciden")
            print("Clave cambiada exitosamente")
        # La salida más larga es la de cambiar la contraseña y aquí uso bucles while para comprobarla
else: print("Demasiados intentos, cuenta bloqueada")
# Finalmente si se intenta más de 3 veces entonces se bloquea