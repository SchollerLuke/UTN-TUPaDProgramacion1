energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = ""
cont=1

# Se declaran todas las variables a utilizar

print("\n¿Estas listo para escapar de la sala?")
print("\n| | | | | | |  HISTORIA  | | | | | | |") 
print("Eres un agente que intenta abrir una bóveda con 3 cerraduras.")
print("Tenés energía y tiempo limitados.")
print("Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.")

# Se presenta el juego con una historia y se detalla el objetivo

while True:
    nombre=input("\nIngrese su nombre de agente: ")
    if nombre.isalpha(): break
    else: print("Error: el nombre no es válido")

# Se ingresa el nombre del jugador y se comprueba que sea válido

print("\n| | | | | | | JUEGO INICIADO | | | | | | |")

# Inicia el juego

while True:
    print(f"\nNombre de agente: {nombre}\nEnergía: {energia}\nTiempo: {tiempo}\nCerraduras Abiertas: {cerraduras_abiertas}")
    print("\nMENU\n1) Forzar cerradura (costo: -20 energía, -2 tiempo)")
    print("2) Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3) Descansar (costo: +15 energía (máx 100), -1 tiempo)\n   Cuidado: Si la alarma esta activa -10 energía")
    while True:
        opcion=input("Opcion: ")
        if opcion.isdigit() and int(opcion) >= 1 and int(opcion) <= 3: break
        else: print("Error: la opción ingresada no es válida")
    opcion=int(opcion)

    # Se establece el menú de opciones dentro del juego y se compreba que la opción elegida sea válida
    # Se convierte el string ingresado en int

    if opcion == 1 and cont < 3:
        energia-=20
        tiempo-=2
        cont+=1
        # Si la opción es 1 y el contador es menor a 3 entonces descuenta la energía y tiempo indicados
        # Suma un contador para saber cuantas veces fue utilizada esta opción
        if energia < 40:
            print("\nAlerta: La energía esta por debajo de 40, estas muy cansado. Hay riesgo de que actives la alarma")
            while True:
                num=input("Ingrese un número del 1 al 3: ")
                if num.isdigit() and int(num) >= 1 and int(num) <= 3: break
                else: print("Error: el número ingresado no es válido")
            num=int(num)
            # Si la energía es menor a 40 entonces pide un numero del 1 al 3
            if num == 3:
                print("ALARMA ACTIVADA!!")
                alarma=True
            else: ("La alarma no se activó")
            # Si el número es 3 entonces la alarma se activa, si no es 3 entonces no
        print("\nBuen trabajo, abriste una cerradura!!")
        cerraduras_abiertas+=1
        # Indica que una cerradura fue abierta y suma una a la variable
    elif opcion == 2:
        energia-=10
        tiempo-=3
        # Si la opción es 2 y el contador es menor a 3 entonces descuenta la energía y tiempo indicados
        for i in range(4):
            codigo_parcial+="A"
            print(f"Codigo: {codigo_parcial}")
            # Utiliza un for para escribir cuatro veces la letra "A" como indicando que se está descubriendo un código
        if len(codigo_parcial) >= 8:
            print("\nBuen trabajo, abriste una cerradura!!")
            cerraduras_abiertas+=1
            codigo_parcial=""
        else: 
            print("\nHackeaste el panel pero aún no descubres el código, ninguna cerradura abierta")
            # Cuando utlizas la opción dos veces entonces se termina de descubrir ya que el largo del código es 8
            # Si no muestra un mensaje de que no se ha podido descubrir todo el código
    elif opcion == 3:
        energia+=15
        tiempo-=1
        # Si la opción es 3 entonces suma energía y resta el tiempo correspondidos
        if alarma == True:
            energia-=10
            # En caso de que la alarma esté activa entonces resta 10 de energía
        print("\nDescansaste, sigue que tu puedes!!")
        # Muestra un mensaje indicando que descansaste
    else:
        print("\nDemasiados intentos de forzar cerradura seguidos, permanece cerrada")
        print("ALARMA ACTIVADA!!")
        alarma=True
        cont=1
        # Solo queda la opción de que el contador de la opción 1 llegue a 3
        # Entonces no se abre ninguna cerradura y se activa la alarma
    if energia <= 0 or tiempo <= 0:
        print("\nSe te acabó el tiempo o la energía y no pudiste escapar de la sala")
        print("DERROTA!!!")
        break
    elif alarma == True and tiempo <= 3:
        print("\nTienes poco tiempo y la alarma esta activa, el sistema se bloqueó, quedaste atrapado")
        print("DERROTA!!!")
        break
    elif cerraduras_abiertas == 3:
        print("\nFelicidades, lograste abrir todas las cerraduras y escapaste de la sala!!")
        print("VICTORIA!!!")
        break
    # Al final el bucle se cierra y el juego se termina cuando se cumple alguna de las opciones finales
    # Quedando en victoria si lograste abrir tres cerraduras y en derrota si se acabó el tiempo o se activó la alarma y quedaba poco tiempo