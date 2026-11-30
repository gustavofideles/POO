import tkinter as tk 
from tkinter import ttk

class AppTabuada:
    def __init__(self,janela):
        self.janela = janela
        self.janela.title("Tabuada")
        self.janela.geometry("320x360")

        self.label_numero = ttk.Label(janela, text="Digite um número:", font=("Arial", 14))
        self.label_numero.pack(pady=5)

        self.entry_numero = ttk.Entry(janela, width=5)
        self.entry_numero.pack(pady=5)

        self.botao_gerar = ttk.Button(janela, text="Gerar", command=self.tabuada)
        self.botao_gerar.pack(pady=5)

        self.janela.bind("<Return>", self.tabuada)

        self.exibir = tk.Text(janela, height = 10, state = "disabled")
        self.exibir.pack(pady=5)

        self.label_status = ttk.Label(janela, text="Status:", font=("Arial", 14))
        self.label_status.pack(pady=5)

        self.botao_limpar = ttk.Button(janela, text="Limpar", command=self.limpar)
        self.botao_limpar.pack(pady=5)

    def tabuada(self, event=None):
        numero_str = self.entry_numero.get()

        try:
            numero = int(numero_str)
            self.label_status.config(text=f"Status: Número Válido")
        except ValueError:
            self.label_status.config(text=f"Status: Número Inválido")
            return

        self.exibir.config(state="normal")
        for i in range(1,11):
            self.exibir.insert(tk.END, f"{numero} x {i} = {numero*i}\n")
        self.exibir.config(state="disabled")

    def limpar(self):
        self.exibir.config(state="normal")
        self.exibir.delete("1.0", tk.END)
        self.exibir.config(state="disabled")
        self.entry_numero.delete("0", tk.END)
        self.label_status.config(text="Status:")


janela = tk.Tk()
app = AppTabuada(janela)
janela.mainloop()