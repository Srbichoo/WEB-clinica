
conjunto = {"santiago",1.81,"instructor"}
        #se hace con {} esta clase de listas y son mutables

 #añadir y eliminar elemento
conjunto.add ("nuevo")
print (conjunto)
conjunto.discard(94)


for e in conjunto:
    print(e)




#diccionario
#ordenes mutables, se representan como : clave-valorsintaxis{elemento:valor,elemento2:valor}
diccionario = {"nombre":"santiago",
"altura":1.81,
 "alias":"santi" }

print (diccionario)
print(diccionario ["nombre"])
print(len(diccionario))

print (diccionario.get("profesion","desempleado"))
                    #es como un if y else
print (diccionario.setdefault ("profesion", "instructor")
       )              

print(diccionario.keys())
print(diccionario.values())
print(diccionario.items())

otro = {"nombre":"yojan"}

diccionario.update (otro)

nuevoElemento = {"sexo":"hombre",}

diccionario.update (nuevoElemento)

print (diccionario)






