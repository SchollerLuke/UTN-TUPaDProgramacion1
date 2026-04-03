lunes1=""
lunes2=""
lunes3=""
lunes4=""
martes1=""
martes2=""
martes3=""
cont_lunes=0
cont_martes=0
opcion=0

# Declaro las variables de todos los turnos, los contadores y la opción

while True:
    nombre_op=input("Ingrese su nombre de operador: ")
    if nombre_op.isalpha(): break
    else: print("Error: nombre inválido")

# Pido el nombre del operador y compruebo que sean solo letras

while True:
    # Inicio el bucle que mantendrá el programa ejecutandose constantemente
    print("\n1) Reservar Turno \n2) Cancelar Turno \n3) Agenda del Día \n4) Resumen General \n5) Cerrar Sistema")
    while True:
        opcion=input("Opcion: ")
        if opcion.isdigit() and int(opcion) >= 1 and int(opcion) <= 5: break
        else: print("Error: la opción ingresada no es válida")
    opcion=int(opcion)
    # Desplego el menú de opciones y compruebo que la opcion ingresada sea un número y esté dentro del rango
    # Convierto el string ingresado en int
    if opcion == 1 or opcion == 2 or opcion == 3:
        while True:
            dia=input("\nElegir día de reserva 1-Lunes / 2-Martes: ")
            if dia.isdigit() and (int(dia) == 1 or int(dia) == 2): break
            else: print("Error: la opción ingresada no es válida")
        dia=int(dia)
        # Le pido al operador ingresar el día y compruebo que sea una opción válida
        # Para no repetir código ejecuto esta misma parte en las tres opciones que la utilizan
        if opcion != 3:
            while True:
                nombre_paciente=input("Ingrese nombre de paciente: ")
                if nombre_paciente.isalpha(): break
                else: print("Error: nombre inválido")
        # Le pido al operador ingresar el nombre del paciente y compruebo que sea un nombre válido
        # Para no repetir código ejecuto esta misma parte en las dos primeras opciones, es decir, ignoro esta parte si es la opción 3
    if opcion == 5: break
    # Opcion 5 rompe el bucle cerrando el sistema
    elif opcion == 1: 
        if dia == 1:
            if lunes1 == nombre_paciente or lunes2 == nombre_paciente or lunes3 == nombre_paciente or lunes4 == nombre_paciente:
                print(f"\nError: {nombre_paciente} ya tiene turno el lunes")
                continue
            # Comprueba si el día seleccionado ya tiene un turno del mismo paciente
            # Si se cumple, utilizo "continue" para saltar el resto del código y continuar en otra iteración del bucle
            if lunes1 == "": lunes1=nombre_paciente
            elif lunes2 == "": lunes2=nombre_paciente
            elif lunes3 == "": lunes3=nombre_paciente
            elif lunes4 == "": lunes4=nombre_paciente
            else: 
                print("\nError: todos los turnos del lunes están reservados")
                continue
            # Asigna el turno correspondiente
            # Si ya están todos los turnos reservados vuelvo a usar "continue"
        if dia == 2:
            if martes1 == nombre_paciente or martes2 == nombre_paciente or martes3 == nombre_paciente:
                print(f"\nError: {nombre_paciente} ya tiene turno el martes")
                continue
            if martes1 == "": martes1=nombre_paciente
            elif martes2 == "": martes2=nombre_paciente
            elif martes3 == "": martes3=nombre_paciente
            else: 
                print("\nError: todos los turnos del martes están reservados")
                continue
            # Aplico lo mismo del lunes para el martes pero con un día menos
        print(f"Turno de {nombre_paciente} reservado existosamente")
    elif opcion == 2:
        if dia == 1:
            if lunes1 == nombre_paciente: lunes1=""
            elif lunes2 == nombre_paciente: lunes2=""
            elif lunes3 == nombre_paciente: lunes3=""
            elif lunes4 == nombre_paciente: lunes4=""
            else: 
                print(f"\nError: {nombre_paciente} no tiene reserva el lunes.")
                continue
            # Cancela el turno y de no haber ninguno con ese nombre utiliza "continue"
        if dia == 2:
            if martes1 == nombre_paciente: martes1=""
            elif martes2 == nombre_paciente: martes2=""
            elif martes3 == nombre_paciente: martes3=""
            else: 
                print(f"\nError: {nombre_paciente} no tiene reserva el martes.")
                continue
            # Aplica lo mismo del lunes
        print(f"Turno de {nombre_paciente} cancelado existosamente")
    elif opcion == 3:
        if dia == 1:
            print("\nTurnos del lunes:")
            if lunes1 != "": print(f"Turno 1: {lunes1}")
            else: print(f"Turno 1: libre")
            if lunes2 != "": print(f"Turno 2: {lunes2}")
            else: print(f"Turno 2: libre")
            if lunes3 != "": print(f"Turno 3: {lunes3}")
            else: print(f"Turno 3: libre")
            if lunes4 != "": print(f"Turno 4: {lunes4}")
            else: print(f"Turno 4: libre")
            continue
        # Hace una lista con todos los turnos del lunes
        # Si hay un turno no asignado entonces escribe "libre"
        if dia == 2:
            print("\nTurnos del martes:")
            if martes1 != "": print(f"Turno 1: {martes1}")
            else: print(f"Turno 1: libre")
            if martes2 != "": print(f"Turno 2: {martes2}")
            else: print(f"Turno 2: libre")
            if martes3 != "": print(f"Turno 3: {martes3}")
            else: print(f"Turno 3: libre")
            continue
        # Aplica lo mismo del lunes
    elif opcion == 4:
        print("\nTurnos del lunes:")
        if lunes1 != "": 
            print(f"Turno 1: {lunes1}")
            cont_lunes+=1
        else: print(f"Turno 1: libre")
        if lunes2 != "":
            print(f"Turno 2: {lunes2}")
            cont_lunes+=1
        else: print(f"Turno 2: libre")
        if lunes3 != "":
            print(f"Turno 3: {lunes3}")
            cont_lunes+=1
        else: print(f"Turno 3: libre")
        if lunes4 != "": 
            print(f"Turno 4: {lunes4}")
            cont_lunes+=1
        else: print(f"Turno 4: libre")
        print("\nTurnos del martes:")
        if martes1 != "":
            print(f"Turno 1: {martes1}")
            cont_martes+=1
        else: print(f"Turno 1: libre")
        if martes2 != "": 
            print(f"Turno 2: {martes2}")
            cont_martes+=1
        else: print(f"Turno 2: libre")
        if martes3 != "":
            print(f"Turno 3: {martes3}")
            cont_martes+=1
        else: print(f"Turno 3: libre")
        # Imprime una lista con todos los turnos del lunes y del martes
        # Si no hay turno asignado entonces imprime "libre"
        # Aumentan los contadores del lunes y del martes si hay turnos asignados
        if cont_lunes > cont_martes: print("\nEl día con más turnos es el Lunes")
        elif cont_lunes < cont_martes: print("\nEl día con más turnos es el Martes")
        else: print("\nAmbos días tienen la misma cantidad de turnos")
        # Utilizando los contadores compara que día tiene más turnos o si son iguales
        cont_lunes=0
        cont_martes=0
        # Reinicia los contadores