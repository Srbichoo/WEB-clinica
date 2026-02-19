Yes= input("escriban (Y) para ver el tiempo de respuesta termica del rack, presione (N) para cancelar:").upper()
distancia = 3
velocidad = 0.6
velocidad2 = 1.2
FormulaTiempo =  distancia / velocidad
FormulaTiempo2 =  distancia / velocidad2
Despejar = distancia / 3
TiempoMaximo = 10

if Yes == ("Y"):
    print ("El aire tarda en vieajar",FormulaTiempo , "segundos en responder, y si la velocidad fuera de 1.2 el resultado seria",FormulaTiempo2 ,"segundos", "y el tiempo despejado es de", Despejar , "segundo" )
    if FormulaTiempo <= TiempoMaximo:
        print ("La primera velocidad es adecuada")
        if FormulaTiempo2 <= TiempoMaximo:
            print ("La segunda velocidad es adecuada")
        else:
            print ("la segunda velocidad no es adecuada")

    else:
        print ("la velociadad no es adecuada")

elif Yes == ("N"):
    print ("ejecucion cancelada")
else:
    print ("caracter invalido")


