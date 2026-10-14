#Exercício 2: ContaBancaria e ContaPoupanca (herança + super)   
#Crie a classe pai ContaBancaria:   

#Atributos protegidos: _titular, _saldo (padrão 0.0)    
#Métodos depositar(valor) (valor > 0) e sacar(valor) (valor > 0 e ≤ saldo)    
#Método __str__    
#Agora a filha ContaPoupanca(ContaBancaria) que:   

#Usa super().__init__() e adiciona _aniversario    
#Adiciona aplicar_rendimento(taxa): aumenta o saldo   
#Teste: crie uma poupança, deposite, aplique rendimento de 1% e imprima.   

class ContaBancaria: 
    def __init__(self, titular, saldo=0.0):
        self._titular = titular 
        self._saldo = saldo 

    def depositar(self, valor):
        if valor > 0: 
            self._saldo = self._saldo + valor 
        else: 
            raise ValueError

    def sacar(self, valor):
        if 0< valor <= self._saldo:
            self._saldo = self._saldo - valor 
        else:
            raise ValueError("O valor solicitado para saque é maior que o saldo!")

    def __str__(self):
        return f"Titular: {self._nome}, Saldo: R${self._saldo:.2f}"

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, idade):
        super().__init__(titular, saldo)
        self.idade = idade

    def aplicar_rendimento(self, taxa):
        self._saldo = self._saldo *taxa
        print(f"Saldo com rendimento R${self._saldo:.2f}")

    def aniversario(self):
        self.idade = self.idade + 1
        print(f"Idade: {self.idade}")

    def __str__(self):
        return f"Titular: {self._titular}, Saldo: R${self._saldo:.2f}"

p1 = ContaPoupanca("Gustavo", 1000, 20)
p1.sacar(500)
print(p1)

p1.depositar(2000)
print(p1)

p1.aniversario()


p1.aplicar_rendimento(1.1)

