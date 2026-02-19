

#converson gradso celsius a fanhrenheit y de fanhrenheit a celsius
#tambien convierte celsus a kelvin.
print("-----------------------------------------------------------")
print("conversor de celsius a fanhrenheit, y de celsius a kelvin.")
print("-----------------------------------------------------------")
grados = float(input("ingrese la temperatura a convertir:"))


selec = input ( "Es fanhrenheit (f) o celsius (c):")

if selec == ("f"):
    celsius = (grados -32) * 5/9
    print(celsius , "c")
elif selec == ("c"):
    fare =grados * 1.8 +32
    print (fare, "f")
else:
    print("igrese un caracter valido.")

print("-------------------------------")
print("Celsius a kelvin.")
print("-------------------------------")


if selec == ("f"):
 print( "y sus grados kelvin equivalen a" , celsius + 273.15 ,"kelvin")
else:
    print ("no hay grados celsius")
print("---------------------------------------------------------")
print("conversor de kilovatios a vatios y de vatios a kilovatios")
print("---------------------------------------------------------")
energia = float (input("ingrese la cantidad de energia:"))

selec2 = input("Es kilovatios (k) son vatios (w):")

if selec2 == ("k"):
    vatios = (energia * 1000)
    print (vatios)
elif selec2 == ("w"):
    kilovatios = (energia / 1000)
    print (kilovatios)
else:
    print ("elija un caracter valido")
print("----------------------------------------------------------------------------------")
print("Cantidad de energia consumida en cierta cantidad de horas, la potencia es de 500w")
print("----------------------------------------------------------------------------------")


tiempo= int (input("ingrese cantidad de horas:"))

potencia= 500

print ("la energia que consume en esas horas es de", 500 * tiempo)

print("-------------------------------")
print("Area de figuras Geometricas.")
print("-------------------------------")

Figuras = float(input("cuadrado (1) triangulo (2) rectangulo(3):"))

Tamaño = float(input("ingrese base (sera visto en centimetros):"))
Tamaño2 = float(input("ingrese altura (sera visto en centimetros):"))

if Figuras == (2):
    calculo1 = (Tamaño * Tamaño2 )
    resultado= (calculo1 / 2)
    print("La area del triangulo es de:", resultado, "cm")
elif Figuras ==(3):
    calculo2 = (Tamaño * Tamaño2)
    print ("La area del rectangulo es de:", calculo2, "cm")
elif Figuras == (1):
    calculo3 = (Tamaño * Tamaño2)
    print ("La area del cuadrado es de:", calculo3, "cm")
else:
    print("ingrese un numero valido.")

print("-------------------------------")
print("Gracias por ver :)")
print("-------------------------------")

