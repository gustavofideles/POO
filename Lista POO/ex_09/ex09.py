import tkinter as tk 
from tkinter import ttk 

class AppConversor: 
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Conversor de Moedas")
        self.janela.geometry("360x240")

        self.label_valor = tk.Label(janela, text="Valor(R$):", font=("Arial", 14))
        self.label_valor.grid(row=0, column=0, padx=5, pady=5)

        self.entry_valor = ttk.Entry(janela, width=5)
        self.entry_valor.grid(row=0, column=1, padx=5, pady=5)

        self.label_moeda = ttk.Label(janela, text="Moeda:", font=("Arial", 14))
        self.label_moeda.grid(row=1, column=0, padx=5, pady=5)

        self.moedas = {
            "Dólar(USD)": ("USD", 5.20),
            "Euro(EUR)": ("EUR", 5.60),
            "Libra(GBP)": ("GBP", 6.50)
            }


        self.combo_moeda = ttk.Combobox(janela, values=list(self.moedas.keys()), state="readonly")
        self.combo_moeda.current(0)
        self.combo_moeda.grid(row=1, column=1, padx=5, pady=5)

        self.botao_converter = ttk.Button(janela, text="Converter", command=self.converter)
        self.botao_converter.grid(row=2, column=1, padx=5, pady=5)

        self.label_resultado = ttk.Label(janela, text="", font=("Arial", 14))
        self.label_resultado.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

        self.label_status = ttk.Label(janela, text="", font=("Arial", 14))
        self.label_status.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    def converter(self):
        valor_str = self.entry_valor.get()
        moeda = self.combo_moeda.get()

        try:
            valor = float(valor_str.replace(",", "."))
        except ValueError:
            self.label_resultado.config(text="")
            self.label_status.config(text="Valor inválido.")
            return

        if valor < 0:
            self.label_resultado.config(text="")
            self.label_status.config(text="Valor deve ser positivo.")
            return

        sigla, cotacao = self.moedas[moeda]
        convertido = valor / cotacao

        reais_texto = f"{valor:.2f}".replace(".", ",")
        convertido_texto = f"{convertido:.2f}".replace(".", ",")

        self.label_resultado.config(text=f"R$ {reais_texto} = {sigla} {convertido_texto}")
        self.label_status.config(text="")


janela = tk.Tk()
app = AppConversor(janela)
janela.mainloop()