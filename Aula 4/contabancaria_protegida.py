class ContaBancaria:
    def __init__(self, titular="", saldo=0.0):
        self.__titular = titular
        self.__saldo = saldo
    def get_titular(self):
            return self.__titular
    
    def get_saldo(self):
            return self.__saldo 
    
    def set_titular(self, novo):
        if novo != "":
            self.__titular = novo
        else: 
            print(f"Titular não pode ser vazio.")

    def set_saldo(self, novo):
        if novo >= 0:
            self.__saldo = novo 
        else: 
            print(f"O saldo não pode ser negativo!")

    def __str__(self):
        return f"Titular da conta: {self.__titular}\nSaldo: {self.__saldo}"

c = ContaBancaria("Gustavo", 8000.0)
print(c.get_titular())
c.set_saldo(7000.0)
print(c)