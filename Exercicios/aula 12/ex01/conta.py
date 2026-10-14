class ContaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo 

    @property
    def titular(self):
        return self.__titular

    @property 
    def saldo(self):
        return self.__saldo 

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Valor para depósito inválido")
        else:
            self.__saldo = self.__saldo + valor 
            print(f"Valor de R$:{valor:.2f} depositado com sucesso!")

    def sacar(self, valor):
        if self.__saldo < valor <=0:
            raise ValueError("Valor para saque inválido!")
        else:
            self.__saldo = self.__saldo - valor
            print(f"Valor de R$:{valor:.2f} sacado com sucesso!")

    def __str__(self):
        return f"{self.titular} -- Saldo: R$:{self.saldo}"

p1 = ContaBancaria("Ana", 1000)
print(p1)
p1.sacar(500)
print(p1)
p1.depositar(2000)
print(p1)

