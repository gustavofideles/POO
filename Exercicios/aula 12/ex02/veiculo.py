from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __init__(self, marca, modelo):
        super().__init__()
        self.__marca = marca
        self.__modelo = modelo 

    @property
    def marca(self):
        return self.__marca

    @property
    def modelo(self):
        return self.__modelo 

    @abstractmethod
    def descricao(self):
        return f"Marca: {self.marca} -- Modelo: {self.modelo}"


class Carro(Veiculo):
    def __init__(self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.__portas = portas

    @property
    def portas(self):
        return self.__portas

    def descricao(self):
        return super().descricao() + f" -- Portas: {self.portas}"


class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas):
        super().__init__(marca, modelo)
        self.__cilindradas = cilindradas

    @property
    def cilindradas(self):
        return self.__cilindradas

    def descricao(self):
        return super().descricao() + f" -- Cilindradas: {self.cilindradas}"


carro = Carro("Chevrolet", "Onix", 4)
moto = Moto("Yamaha", "Fazer", 150)
print(carro.descricao())
print(moto.descricao())