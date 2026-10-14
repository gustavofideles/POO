#Construtor sem parametro:
#class ContaBancaria:
    #def __init__(self):
        #self.titular = ""
        #self.saldo = 0.0
    #def depositar(self, valor):
        #self.saldo = self.saldo + valor
        #print(f"Depositado R$: {valor:.2f}")

#Construtor com parametro 
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo 

conta = ContaBancaria("Ana", 1000)
print(conta.titular)
print(conta.saldo)


class ContaBancaria:
    def __init__(self, titular="", saldo=0.0):
        self.titular = titular
        self.saldo = saldo 
    def depositar(self, valor):
        self.saldo = self.saldo + valor
        print(f"Depositado R$: {valor:.2f}")
    def sacar(self, valor):
        self.saldo = self.saldo - valor
        print(f"Valor sacado: R$ {valor:.2f}")
        


