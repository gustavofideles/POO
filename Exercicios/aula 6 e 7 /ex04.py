#Exercício 2: Esportes (classe abstrata, atributo público)   
#Crie a classe Esporte(ABC) com __init__(self, nome) guardando self.nome (público), um __str__ concreto que retorne self.nome e o método abstrato jogar().   
#Crie Futebol, Basquete e Tenis implementando jogar(): "Com os pes", "Com as maos" e "Com a raquete".   
#Teste: tente Esporte() e mostre o TypeError (o mesmo erro do Veiculo()).   
#Crie campeonato = [Futebol("Futebol"), Basquete("Basquete"), Tenis("Tenis")], percorra e imprima f"{e}: {e.jogar()}".  

from abc import ABC, abstractmethod

class Esporte(ABC):
    def __init__(self, nome):
        self.nome = nome 

    @abstractmethod
    def jogar(self):
        pass 

    def __str__(self):
        return self.nome


class Futebol(Esporte):
    def __init__(self, nome):
        super().__init__(nome)

    def jogar(self):
        return f"Com os pês"

class Basquete(Esporte):
    def __init__(self, nome):
        super().__init__(nome)

    def jogar(self):
        return f"Jogando com as mãos"
    
class Tenis(Esporte):
    def __init__(self, nome):
        super().__init__(nome)

    def jogar(self):
        return f"Jogando com a raquete"



campeonato = [Futebol("Futebol"), Basquete("Basquete"), Tenis("Tenis")]

for e in campeonato:
    print(f"{e}: {e.jogar()}")