print("\n¿Estas listo para luchar?")
print("\n| | | | | | |  HISTORIA  | | | | | | |") 
print("Eres un gladiador que se encuentra encerrado en una Arena con un enemigo.")
print("Debes luchar contra él y ganar para poder escapar.")
print("Ganás si logras bajarle los puntos de vida a 0.")

# Inicia el juego contando la historia y el objetivo

while True:
    nombre=input("\nIngrese su nombre de gladiador: ")
    if nombre.isalpha(): break
    else: print("Error: Solo se permiten letras")

    # Pide al usuario ingresar su nombre de gladiador y comprueba que sea válido

vida_gladiador=100
vida_enemigo=100
pociones_vida=3
daño_gladiador=15
daño_enemigo=12
turno_gladiador=True
critico=1

# Establece el valor de todas las variables iniciales

print("\n| | | | | | | JUEGO INICIADO | | | | | | |")

while True:
    print(f"\nVida del Gladiador: {vida_gladiador}")
    print(f"Vida del Enemigo: {vida_enemigo}")
    print(f"Pociones de Vida: {pociones_vida}")
    print("\nMENU")
    print("1) Ataque Pesado")
    print("2) Ráfaga Veloz")
    print("3) Curar")
    # Inicia el juego e indica la vida de los personajes, las pociones y las opciones del menú
    # Esto se repite hasta que se rompa el bucle
    while True:
        opcion=input("Opcion: ")
        if opcion.isdigit() and int(opcion) >= 1 and int(opcion) <= 3: break
        else: print("Error: la opción ingresada no es válida")
    opcion=int(opcion)
    # Pide al usuario ingresar la opción y comprueba si es dígito y si se ecuentra en el rango
    # Luego convierte la opción ingresada en int
    if opcion == 1:
        if vida_enemigo >= 20: critico=1
        else: critico=1.5
        vida_enemigo-=daño_gladiador*critico
        print(f"\n¡Atacaste al enemigo por {daño_gladiador*critico} puntos de daño!")
        # Si la opción es 1 y la vida del enemigo es mayor o igual a 20 entonces no hay critico
        # Si la vida del enemigo es menor a 20 entonces hay critico de 1.5
        # Utilizo la variable critico y la multiplico por el daño base del gladiador
    elif opcion == 2:
        print("")
        for i in range(3):
            vida_enemigo-=5
            print("Golpe conectado por 5 de daño")
            # Si la opcion es 2 entonces utilizo el for para hacer una ráfaga de golpes de 5 de daño
    elif opcion == 3:
        if pociones_vida > 0:
            vida_gladiador+=30
            pociones_vida-=1
            print("\nTe has curado 30 puntos de vida")
        else: print("\n¡No quedan pociones!")
        # Si la opcion es 3 entonces se usa una pocion de vida en caso de que halla y se aumenta 30 puntos la vida del gladiador
        # Si no hay pociones se lo indica al usuario y el gladiador no se cura
    if vida_enemigo <= 0: 
        print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
        break
    # En caso de acabar con la vida del enemigo, el gladiador gana y se rompe el bucle finalizando el juego
    vida_gladiador-=daño_enemigo
    print("¡El enemigo te atacó por 12 puntos de daño!")
    # Ataca el enemigo
    if vida_gladiador <= 0: 
        print("\nDERROTA. Has caído en combate.")
        break
    # Si se acaba la vida del gladiador el enemigo gana y se rompe el bucle finalizando el juego