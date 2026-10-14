#Criando uma classe

class Filme():
    def __init__(self, titulo, descricao, arquivo):

        self.titulo = titulo
        self.descricao = descricao
        self.arquivo = arquivo

    def assistir_filme(self,):
        duracao = self.calcular_duracao() 
        print("Dar play no arquivo de video", self.arquivo)
        print("Que tem ", duracao, "minutos")

    def mostra_info(self):

        print("Título: ", self.titulo)
        print("Descrição: ", self.descricao)
        print("O arquivo é: ", self.arquivo)

    def calcular_duracao(self):
        return 150


filme1 = Filme("O condi de monte cristo","filme de ação","condi.mp4")
filme1.mostra_info()
filme1.calcular_duracao()


    