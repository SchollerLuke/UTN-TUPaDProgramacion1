precio_total=0
precio_desc=0
ahorro=0

# Tengo la necesidad de declarar estas tres variables ya que luego se suman a si mismas y requieren iniciar en un valor

while True:
    nombre=input("Ingrese su nombre: ")
    if nombre.isalpha(): break
    else: print("Error: el nombre no es válido")

# Utilizo el bucle while para ingresar el nombre y comprobarlo con isalpha()
# Si se cumple entonces el bucle se termina con break, de lo contrario sigue, mostrando un error

while True:
    cant=input("Ingrese la cantidad de productos que desea comprar: ")
    if cant.isdigit() and int(cant) > 0: break
    else: print("Error: la cantidad no es válida")        
cant=int(cant)

# Utilizo el bucle while para ingresar la cantidad de productos y comprobarlo con isdigit() y que sea mayor a 0
# Si se cumple entonces el bucle se termina con break, de lo contrario sigue, mostrando un error
# Al finalizar el bucle, convierto el string ingresado en int

for i in range(1,cant+1):
    # Utilizo el bucle for con la cantidad de productos
    while True:
        precio_producto=input(f"Ingrese el precio del {i}º producto: ")
        if precio_producto.isdigit() and int(precio_producto) > 0: break 
        else: print("Error: el precio no es válido")
    precio_producto=int(precio_producto)
    precio_total+=precio_producto

    # De nuevo con el bucle while compruebo si es digito o es mayor a 0
    # Si se cumple el bucle se termina, si no muestra error
    # Convierto el string en int y lo sumo al total

    while True:
        desc=input("¿Tiene descuento? S/N: ").upper()
        if desc.isalpha() and (desc=="S" or desc=="N"): break
        else: print("Error: ingrese S o N")
    if desc=="S":
        ahorro+=precio_producto*0.1
        precio_producto*=0.9
    precio_desc+=precio_producto

    # Compruebo otra vez con el bucle while y convierto lo ingresado en mayúscula
    # Si cumple isalpha() y es S o N entonces el bucle se termina, de lo contrario muestra error
    # Si la respuesta es S entonces calcula el ahorro y el precio del producto con descuento y lo suma al total

print("Total sin descuentos:", precio_total)
print("Total con descuentos:", precio_desc)
print("Ahorro:", ahorro)
print(f"Promedio por producto: {(precio_desc/cant):.2f}")

# Finalmente imprime todos los resultados por pantalla