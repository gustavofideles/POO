import tkinter as tk
from tkinter import ttk

class AppNotas:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Registro de Notas")
        self.janela.geometry("340x260")

        self.label_nome = ttk.Label(janela, text="Nome:", font=("Arial", 14))
        self.label_nome.grid(row=0, column=0, padx=5, pady=5)

        self.entry_nome = ttk.Entry(janela, width=10)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5)

        self.label_nota1 = ttk.Label(janela, text="Nota 1:", font=("Arial", 14))
        self.label_nota1.grid(row=1, column=0, padx=5, pady=5)

        self.entry_nota1 = ttk.Entry(janela, width=10)
        self.entry_nota1.grid(row=1, column=1, padx=5, pady=5)

        self.label_nota2 = ttk.Label(janela, text="Nota 2:", font=("Arial", 14))
        self.label_nota2.grid(row=2, column=0, padx=5, pady=5)

        self.entry_nota2 = ttk.Entry(janela, width=10)
        self.entry_nota2.grid(row=2, column=1, padx=5, pady=5)

        self.label_nota3 = ttk.Label(janela, text="Nota 3:", font=("Arial", 14))
        self.label_nota3.grid(row=3, column=0, padx=5, pady=5)

        self.entry_nota3 = ttk.Entry(janela, width=10)
        self.entry_nota3.grid(row=3, column=1, padx=5, pady=5)

        self.label_nota4 = ttk.Label(janela, text="Nota 4:", font=("Arial", 14))
        self.label_nota4.grid(row=4, column=0, padx=5, pady=5)

        self.entry_nota4 = ttk.Entry(janela, width=10)
        self.entry_nota4.grid(row=4, column=1, padx=5, pady=5)

        self.botao_calcular = ttk.Button(janela, text="Calcular média", command=self.calcular)
        self.botao_calcular.grid(row=5, column=0, padx=5, pady=5)  

        self.label_resultado = ttk.Label(janela, text="", font=("Arial", 14))
        self.label_resultado.grid(row=5, column=1, padx=5, pady=5)


    def calcular(self):
        nome_sujo = self.entry_nome.get()
        nota1_str = self.entry_nota1.get()
        nota2_str = self.entry_nota2.get()
        nota3_str = self.entry_nota3.get()
        nota4_str = self.entry_nota4.get()

        lista_notas_str = [nota1_str, nota2_str, nota3_str, nota4_str]
        lista_notas = []

        try:
            nome = nome_sujo.strip()
        except ValueError:
                self.label_resultado.config(text=f"Nome inválido")
                return

        if len(nome) == 0:
                self.label_resultado.config(text=f"Nome inválido")
                return
            

        for nota in lista_notas_str:
            try:
                nota = float(nota.replace(",", "."))
                lista_notas.append(nota)
            except ValueError: 
                self.label_resultado.config(text=f"Nota inválida: {nota}")
                return

            if nota < 0 or nota > 10: 
                self.label_resultado.config(text=f"Nota inválida: {nota}")
                return

        media_final = sum(lista_notas)/len(lista_notas)
        
        if media_final >= 7:
            situacao = "Aprovado"
        elif media_final >= 5 and media_final < 7:
            situacao = "Recuperação"
        else:
            situacao = "Reprovado"

        self.label_resultado.config(text=f"ALuno: {nome}, Média: {media_final:.2f}, Situação: {situacao}")
        

        



        

        



janela = tk.Tk()
app = AppNotas(janela)
janela.mainloop()