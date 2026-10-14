class Pessoa():
    def __init__(self, nome, idade): 
        self.nome = nome
        self.idade = idade 

    def apresentar(self):
        print(f"Olá, eu sou {self.nome} e tenho {self.idade} anos.")

    def fazer_aniversário(self): 
        self.idade = self.idade + 1 
        print(f"Parabéns, {self.nome}! Agora você tem {self.idade} anos.")

pessoa1 = Pessoa("Gustavo", 20)
pessoa1.apresentar()
pessoa1.fazer_aniversário()
pessoa1.fazer_aniversário()
pessoa1.fazer_aniversário()