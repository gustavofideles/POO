import math

class Circulo():
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * self.raio**2 
    
    def calcular_perimetro(self): 
        return  2 * math.pi * self.raio
        

    def mostrar(self): 
        perimetro = self.calcular_perimetro()
        area = self.calcular_area()
        print(f"Círculo de raio {self.raio}: Área = {area}, Perimetro: {perimetro}.")

circulo = Circulo(3)
circulo.mostrar()


