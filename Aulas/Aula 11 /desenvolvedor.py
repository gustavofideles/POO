from funcionario import Funcionario 

class Desenvolvedor(Funcionario):
    def bonus(self):
        return self._salario * 0.20

