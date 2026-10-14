class Pagamento:
    def __init__(self, valor, forma):
        self.__valor = valor 
        self.__forma = forma

    @property
    def valor(self):
        return self.__valor

    def calcular(self):
        return self.valor


class Cartao(Pagamento):
    def __init__(self, valor, forma):
        super().__init__(valor, forma)

    def calcular(self):
        return self.valor*1.03

    def __str__(self):
        return f"Cartão: R$:{self.calcular():.2f}"


class Pix(Pagamento):
    def __init__(self, valor, forma):
        super().__init__(valor, forma)

    def calcular(self):
        return self.valor

    def __str__(self):
        return f"Pix: R$:{self.calcular():.2f}"

    
class Boleto(Pagamento):
    def __init__(self, valor, forma):
        super().__init__(valor, forma)

    def calcular(self):
        return self.valor*1.02

    def __str__(self):
        return f"Boleto: R${self.calcular():.2f}"

lista = [Cartao(100, "Cartão"), Pix(100, "Pix"), Boleto(100, "Boleto")]

for p in lista:
    print(p)

    