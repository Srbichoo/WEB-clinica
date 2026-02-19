print ("fiesta vip, solo puedes pasar si eres mayor de edad y las mujeres tienen descuento.")

generos = ("mujer" , "hombre")#lista
sexo = input("eres hombre o mujer?:").lower()



if sexo not in generos:
    print ("ingrese un genero valido")
    
edad = int(input("cual es tu edad?:"))

if sexo == ("mujer") and edad >= 18:
    print ("puedes pasar y tienes descuento!!!")

elif sexo == ("hombre") and edad >= 18:
    print ("puedes pasar")
else:
    print ("eres menor, vete!!!!") 



    

