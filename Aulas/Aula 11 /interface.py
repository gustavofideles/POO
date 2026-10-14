from funcionario import Funcionario
from desenvolvedor import Desenvolvedor
from gerente import Gerente
import tkinter as tk
from tkinter import ttk

class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Folha de Pagamento") #Título da janela
        self.geometry("800x600") #Tamanho da janela
        self.configure(bg= "#f7f6f5") #Definição da cor do background (fundo)
        estilo = ttk.Style(self)
        estilo.configure("TLabel", background="#f7f6f5", foreground= "#000000")

        ttk.Label(self, text="Nome:").grid(row=0, column=0, padx=10, pady=10)
        self.tf_nome = ttk.Entry(self, width= 25)
        self.tf_nome.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(self, text="Salario").grid(row=1, column=0, padx=10, pady=10)
        self.tf_salario = ttk.Entry(self, width= 25)
        self.tf_salario.grid(row=1, column=1, padx=10, pady=10)

        ttk.Label(self, text="Cargo:").grid(row=2,column=0,padx=10,pady=10)
        self._cargo = ttk.Combobox(self, values=["Desenvolvedor", "Gerente"], state= "readonly")
        self._cargo.grid(row=2, column=1, padx=10, pady=11)

        ttk.Button(self,text="Calcular", command=self.calcular).grid(row=3,column=0, padx=10, pady=10)
        ttk.Button(self,text="Mostrar", command=self.mostrar).grid(row=3, column=1, padx=10, pady=10)
        ttk.Button(self,text="Sair", command=self.destroy).grid(row=3,column=2, padx=10, pady=10)

        ttk.Label(self,text="Resultado:").grid(row=4, column=0, padx=10,pady=10)

        self.lb_resultado = ttk.Label(self,text="", background= "#f7f6f5", foreground="#000000")
        self.lb_resultado.grid(row=5, column=2, padx= 10, pady=10)

    def calcular(self, event=None):
        salario = float(self.tf_salario.get())
        cargo = self.cargo.get()
        if cargo == "Desenvolvedor":
            funcionario = Desenvolvedor(self.tf_nome, self.tf_salario, "CLT")
        else:
            funcionario = Gerente(self.tf_nome.get(), self.tf_salario.get())
        self.lb_resultado.config(text=str(funcionario))


    def mostrar(self):
        pass

    


Interface = Interface()
Interface.mainloop()

