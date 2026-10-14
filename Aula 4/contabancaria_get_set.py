class ContaBancaria:
    def __init__(self, titular="", saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def get_titular(self):
        return self.titular

    def get_saldo(self):
        return self.saldo 

    def set_titular(self, novo):
        if novo != "":
            self.titular = novo
        else: 
            print(f"Titular não pode ser vazio.")
    def set_saldo(self, novo):
        if novo >= 0:
            self.saldo = novo 
        else: 
            print(f"O saldo não pode ser negativo!")

c = ContaBancaria()
c.set_saldo(-1000.0)
print(c.get_saldo())
c.set_titular("Paulo")
print(c.get_titular())