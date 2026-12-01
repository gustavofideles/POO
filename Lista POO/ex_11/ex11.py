import tkinter as tk 
from tkinter import ttk 

class AppCadastro:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Agenda de Contatos")
        self.janela.geometry("600x420")

        self.label_nome = ttk.Label(janela, text="Nome:", font=("Arial",14))
        self.label_nome.grid(row=0, column=0, padx=5, pady=5)
        self.entry_nome = ttk.Entry(janela, width=10)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5)

        self.label_telefone = ttk.Label(janela, text="Telefone:", font=("Arial",14))
        self.label_telefone.grid(row=1, column=0, padx=5, pady=5)
        self.entry_telefone = ttk.Entry(janela, width=10)
        self.entry_telefone.grid(row=1, column=1, padx=5, pady=5)

        self.label_email = ttk.Label(janela, text="E-mail", font=("Arial",14))
        self.label_email.grid(row=2, column=0, padx=5, pady=5)
        self.entry_email = ttk.Entry(janela, width=10)
        self.entry_email.grid(row=2, column=1, padx=5, pady=5)

        self.botao_adicionar = ttk.Button(janela, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=3, column=0, padx=5, pady=5)

        self.botao_editar = ttk.Button(janela, text="Editar", command=self.editar)
        self.botao_editar.grid(row=3, column=1, padx=5, pady=5)

        self.botao_excluir = ttk.Button(janela, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=3, column=2, padx=5, pady=5)

        self.botao_limpar = ttk.Button(janela, text="Limpar", command=self.limpar)
        self.botao_limpar.grid(row=3, column=3, padx=5, pady=5)

        self.label_status = ttk.Label(janela, text="", font=("Arial", 14))
        self.label_status.grid(row=4, column=0, padx=5, pady=5)

        self.tabela = ttk.Treeview(janela, columns=("nome", "telefone", "e-mail"), show="headings")
        self.tabela.heading("nome", text="Nome")
        self.tabela.column("nome", width=200)
        self.tabela.heading("telefone", text="Telefone")
        self.tabela.column("telefone", width=200)
        self.tabela.heading("e-mail", text="E-mail")
        self.tabela.column("e-mail", width=200)
        self.tabela.grid(row=5, column=0,columnspan=4, padx=5, pady=5)
        self.tabela.bind("<<TreeviewSelect>>", self.selecionar)
        
    

        
    def adicionar(self):
        nome_sujo = self.entry_nome.get()
        telefone_str = self.entry_telefone.get()
        email_sujo = self.entry_email.get()

        nome = nome_sujo.strip()
        telefone = telefone_str.strip()
        email = email_sujo.strip()

        if len(nome) == 0 or len(telefone) == 0:
            self.label_status.config(text="Preencha os campos obrigatórios")
            return
        elif not "@" in email or not "." in email:
            self.label_status.config(text="Preencha o e-mail corretamente")
            return

        self.tabela.insert("", "end", values=(nome, telefone, email))
        self.label_status.config(text="Cadastro realizado com sucesso!")


    def editar(self):
        pass

    def excluir(self):
        selecionado = self.tabela.selection()

        if not selecionado:
            self.label_status.config(text="A seleção está vazia")
            return
        
        self.tabela.delete(selecionado[0])


    def limpar(self):
        self.entry_nome.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.label_status.config(text="")

    def selecionar(self, event=None):
        selecionado = self.tabela.selection()
        if not selecionado:
            return
        
        item = selecionado[0]
        valores = self.tabela.item(item, "values")

        self.entry_nome.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)

        self.entry_nome.insert(0, valores[0])
        self.entry_telefone.insert(0, valores[1])
        self.entry_email.insert(0, valores[2])
        


            
        


janela = tk.Tk()
app = AppCadastro(janela)
janela.mainloop()