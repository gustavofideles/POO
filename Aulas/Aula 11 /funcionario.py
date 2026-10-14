class Funcionario:
    def __init__(self, nome, salario, regime):
        self._nome = nome 
        self._salario = salario 
        self._regime = regime

        @property
        def nome(self):
            return self._nome

        @property
        def salario(self):
            return self._salario

        @property
        def regime(self):
            return self._regime 

        #set 
        @nome.setter
        def nome(self, novo):
            self._nome = novo 

        @salario.setter
        def salario(self, novo):
            self._salario = novo 

        @regime.setter
        def regime(self, novo):
            self._regime = novo 

    def bonus(self):
            return self._salario * 0.10
    

    def __str__(self):
            return f"{self._nome} ({self._regime}) - bônus R$ {self.bonus():.2f}"
    
            

f = Funcionario("Emilia", "111", "40 - DE")

