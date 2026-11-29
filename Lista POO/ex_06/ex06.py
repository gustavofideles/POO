import tkinter as tk
from tkinter import ttk

class AppCadastro:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Cadastro de Usuário")
        self.janela.geometry("380x280")

        self.label_nome = ttk.Label(janela, text="Nome:", font=("Arial", 14))
        self.label_nome.grid(row=0, column=0, padx=5, pady=5)

        self.label_email = ttk.Label(janela, text="E-mail:", font=("Arial", 14))
        self.label_email.grid(row=1, column=0, padx=5, pady=5)

        self.label_idade = ttk.Label(janela, text="Idade:", font=("Arial", 14))
        self.label_idade.grid(row=2, column=0, padx=5, pady=5)

        self.entry_nome = ttk.Entry(janela, width=10)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5)

        self.entry_email = ttk.Entry(janela, width=25)
        self.entry_email.grid(row=1, column=1, padx=5, pady=5)

        self.entry_idade = ttk.Entry(janela, width=5)
        self.entry_idade.grid(row=2, column=1, padx=5, pady=5)

        self.botao_cadastrar = ttk.Button(janela, text="Cadastrar", command=self.cadastrar)
        self.botao_cadastrar.grid(row=4,column=0, padx=5, pady=5)

        self.label_status = ttk.Label(janela, text="Status:", font=("Arial", 14))
        self.label_status.grid(row=3, column=0, padx=5, pady=5)


    def cadastrar(self):
        nome = self.entry_nome.get()
        email = self.entry_email.get()
        idade = self.entry_idade.get()

        nome_valido = nome.strip()
        if len(nome_valido) < 3:
            self.label_status.config(text=f"Status: Nome inválido. Mínimo 3 caracteres")
            self.label_nome.config(background="#D30B0B")
            return
        
        email_valido = email.strip()
        if not "@" in email_valido or not "." in email_valido:
            self.label_status.config(text="Status: E-mail inválido")
            self.label_email.config(background="#D30B0B")
            return

        try:
            idade_valida = int(idade)
        except ValueError:
            self.label_status.config(text="Status: Idade inválida")
            return
        
        if idade_valida < 1 or idade_valida > 120:
            self.label_status.config(text="Status: Idade inválida")
            self.label_idade.config(background="#D30B0B")
            return

        self.label_status.config(text="Cadastro realizado com sucesso!")
        self.entry_nome.delete("0", tk.END)
        self.entry_email.delete("0", tk.END)
        self.entry_idade.delete("0", tk.END)

        
        
   




janela = tk.Tk()
app = AppCadastro(janela)
janela.mainloop()