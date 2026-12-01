import tkinter as tk 
from tkinter import ttk 

class AppCPF: 
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Validador de CPF")
        self.janela.geometry("320x180")

        self.janela.bind("<Return>", self.validar)

        self.label_cpf = ttk.Label(janela, text="Digite o CPF abaixo", font=("Arial", 14))
        self.label_cpf.pack(pady=5)

        self.texto = tk.Text(janela, width=15)
        self.texto.pack(pady=5)

        self.botao_validar = ttk.Button(janela, text="Validar", command= self.validar)
        self.botao_validar.pack(pady=5)

        self.label_resultado = ttk.Label(janela, text="", font=("Arial", 14))
        self.label_resultado.pack(pady=5)

        self.botao_limpar = ttk.Button(janela, text="Limpar", command=self.limpar)
        self.botao_limpar.pack(pady=5)

    def validar(self, event=None):
        cpf_str = self.texto.get("0.0", tk.END)

        cpf = cpf_str.strip().replace(".", "").replace("-", "")

        if len(cpf) != 11: 
            self.label_resultado.config(text=f"CPF inválido", background="#E90202")
        else: 
            self.label_resultado.config(text=f"CPF válido", background="#32B10B")


    def limpar(self):
        self.label_resultado.config(text="")
        self.texto.delete("0.0", tk.END)


            


janela = tk.Tk()
app = AppCPF(janela)
janela.mainloop()