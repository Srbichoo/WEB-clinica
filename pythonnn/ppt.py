
opciones = ("piedra", "papel", "tijera")

print ("bienvenido a piedra papel o tijera!")

jugador1 = (input("elige piedra papel o tijera: ")).lower()
jugador2 = (input("elige piedra papel o tijera: ")).lower()

if jugador1 not in opciones:
    print ("Caracter no valido.")
elif jugador2 not in opciones:
    print ("caracter no valido")

print (F"el jugador 1 ha escogido" , jugador1 ,"y el jugador 2", jugador2)

if jugador1 == jugador2:
    print ("es un empate")

 
elif (jugador1 == "piedra" and jugador2 == "tijera") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijera" and jugador2 == "papel"):
    print ("gano el jugador 1")

else:
    print ("gano el jugador 2")


