#Exercício 3: Formas com Polimorfismo    
#Crie a classe Forma com o método area() que retorna 0. Depois crie 3 subclasses que sobrescrevem area():    

#Circulo(Forma): atributo _raio; area() = math.pi * raio ** 2    
#Retangulo(Forma): atributos _base, _altura; area() = base * altura    
#Triangulo(Forma): atributos _base, _altura; area() = base * altura / 2   
#Teste (use o polimorfismo!): crie uma lista com um círculo (raio 3), um retângulo (2×5) e um triângulo (4×3);   
#percorra a lista e imprima a área de cada um.   

import math 

class Forma:
    def __init__(self):
        pass

    def area(self):
        return 0

class Circulo(Forma):
    def __init__(self, raio):
        super().__init__()
        self.raio = raio

    def area(self):
        area = self.raio**2 * math.pi
        print(f"Area do circulo: {area}")

class Retangulo(Forma):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura

    def area(self):
        area = self.base * self.altura
        print(f"Area do retangulo: {area}")
    

class Triangulo(Forma):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base 
        self.altura = altura 

    def area(self):
        area = (self.base * self.altura)/2
        print(f"Area do triangulo: {area}")

c1 = Circulo(5)
ret = Retangulo(4,5)
tri = Triangulo(4,3)

c1.area()
ret.area()
tri.area()

