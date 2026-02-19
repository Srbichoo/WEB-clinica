celulcar1_marca =("smasung")
celulcar2_marca =("apple")
celulcar3_marca =("huawei")

celular1_modelo = ("s20")
celular2_modelo = ("17 pro max")
celular3_modelo = ("p20")

celulcar1_camara = ("48mp")
celulcar2_camara = ("48mp")
celulcar3_camara = ("10mp")



#Primera clase estatica
modelo = ("17 pro max")
camara = ("48mp")

class Celular1():
      marca = ("samasung")
      modelo = ("s20")
      camara = ("48mp")
class Celular2():
    marca = ("sss")

class Celular3():
      marca = ("huawei")
      modelo = ("p20")
      camara = ("10mp")


celulcar1_marca = Celular1 ()
celulcar2_marca = Celular2 ()
celulcar3_marca = Celular3 ()


#clase dinameca = se puede modificar


class celularDinamico:
   def __init__(self,marca,modelo,camara):
    self.marca = marca
    self.modelo = modelo
    self.camara= camara

   def llamar(self):
      print (f"estoy llamando desde un {self.modelo}")
       

celular_01 = celularDinamico("samsung","s20","48mp")
celular_02 = celularDinamico("apple","iphone 17","48mp")
celular_03 = celularDinamico("huawei","p20","10mp")
