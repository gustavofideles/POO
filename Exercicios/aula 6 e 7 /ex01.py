#Exercício 1: Empregado e Gerente (herança)    
#Crie a classe pai Empregado:   

#Atributos protegidos: _nome, _salario (padrão 0.0)    
#Getters, setter set_salario com validação (salário ≥ 0) e __str__     
#Agora a filha Gerente(Empregado) que:   

#Usa super().__init__() no construtor    
#Adiciona o atributo _departamento    
#Sobrescreve o __str__ para incluir o departamento    
#Teste: crie um gerente, imprima, aumente o salário pelo setter.   

class Empregado:
    def __init__(self, nome, salario=0.0):
        self._nome = nome
        self._salario = salario

    def get_salario(self):
        return self._salario

    def get_nome(self):
        return self._nome

    def set_salario(self, valor):
        if valor >= 0:
            self._salario = valor
        else:
            raise ValueError("Salário não pode ser negativo!")

    def __str__(self):
        return f"Empregado: {self._nome}, Salário = R$ {self.get_salario():.2f}"

class Gerente(Empregado):
    def __init__(self, nome, salario, departamento):
        super().__init__(nome, salario)
        self.departamento = departamento

    def __str__(self):
        return f"Gerente: {self._nome}, Salário: {self.get_salario():.2f}, Departamento: {self.departamento}"

p1 = Gerente("Gustavo", 1000, "Setor de T.I")
print(p1)

p1.set_salario(-10)
print(p1)