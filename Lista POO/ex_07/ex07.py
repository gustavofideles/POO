import tkinter as tk 
from tkinter import ttk

class AppParcela:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Simulador de Parcelas")
        self.janela.geometry("360x240")

        self.label_valor = ttk.Label(janela, text="Valor total(R$):", font=("Arial", 14))
        self.label_valor.grid(row=0, column=0, padx=5, pady=5)

        self.entry_valor = ttk.Entry(janela)
        self.entry_valor.grid(row=0, column=1, padx=5, pady=5)

        self.label_taxa = ttk.Label(janela, text="Taxa de juros mensal(%):", font=("Arial", 14))
        self.label_taxa.grid(row=1, column=0, padx=5, pady=5)

        self.entry_taxa = ttk.Entry(janela)
        self.entry_taxa.grid(row=1, column=1, padx=5, pady=5)

        self.label_parcelas = ttk.Label(janela, text="Número de Parcelas:", font=("Arial", 14))
        self.label_parcelas.grid(row=2, column=0, padx=5, pady=5)

        self.entry_parcelas = ttk.Entry(janela)
        self.entry_parcelas.grid(row=2, column=1, padx=5, pady=5)

        self.botao_calcular = ttk.Button(janela, text="Calcular", command=self.calcular)
        self.botao_calcular.grid(row=3,column=0, padx=5, pady=5)

        self.label_resultado = ttk.Label(janela, text="Valor de cada parcela:", font=("Arial", 14))
        self.label_resultado.grid(row=4, column=0, padx=5, pady=5)

    def calcular(self):
        valor_str = self.entry_valor.get()
        taxa_str = self.entry_taxa.get()
        parcelas_str = self.entry_parcelas.get()

        try:
            valor = float(valor_str)
            taxa = float(taxa_str)/100
            parcelas = int(parcelas_str)
        except ValueError:
            raise ValueError("Valores inseridos inválidos")

        if taxa == 0:
            valor_parcela = valor/parcelas
            self.label_resultado.config(text=f"Valor de cada parcela: R$:{valor_parcela:.2f}")
        else:
            valor_parcela = valor * (taxa * (1 + taxa)**parcelas)/(1+taxa)**parcelas - 1
            self.label_resultado.config(text=f"Valor de cada parcela: R$:{valor_parcela:.2f}")



janela = tk.Tk()
app = AppParcela(janela)
janela.mainloop()