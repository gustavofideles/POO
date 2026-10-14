class Pessoa: 
    def __init__(self, nome="", idade=0):
        self.__nome = nome
        self.__idade = idade 

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def set_nome(self, novo): 
        if novo != "":
            self.__nome = novo
        else: 
            print("Nome não pode ser vazio!")

    def set_idade(self, novo):
        if novo != 0:
            self.__idade = novo
        else: 
            print("Idade não pode ser negativa!")

    def __str__(self):
        return f"Nome: {self.__nome}\nIdade: {self.__idade}"

p = Pessoa("Gustavo", 20)
print(p)
p.set_idade(0)
print(p)


            
