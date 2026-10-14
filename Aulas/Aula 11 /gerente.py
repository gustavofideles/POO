from funcionario import Funcionario

class Gerente(Funcionario):
    def bonus(self):
        return self._salario * 0.30
    