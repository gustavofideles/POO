import tkinter as tk
from tkinter import ttk, messagebox

class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de IMC")
        self.geometry("320x220")

        self.rotulo_peso = ttk.Label(self, text="Peso(kg):", font=("Arial", 14))
        self.rotulo_peso.grid(row=0, column=0, padx=10,pady=10)
        self.entry_peso = ttk.Entry(self, width= 5)
        self.entry_peso.grid(row=0, column=1, padx=10,pady=11)

        self.rotulo_altura = ttk.Label(self, text="Altura(m):", font=("Arial", 14))
        self.rotulo_altura.grid(row=1, column = 0, padx=10, pady=10)
        self.entry_altura = ttk.Entry(self, width= 5)
        self.entry_altura.grid(row=1, column=1, padx=10,pady=11)

        self.botao_calcular = ttk.Button(self, text="Calcular", command=self.calcular_imc)
        self.botao_calcular.grid(row=0, column=2, padx=10, pady=10)

        self.botao_limpar = ttk.Button(self, text="Limpar", command=self.limpar)
        self.botao_limpar.grid(row=1, column=2, padx=10, pady=10)

        self.rotulo_resultado = ttk.Label(self, text="IMC:", font=("Arial", 14))
        self.rotulo_resultado.grid(row=2, column=0,columnspan=3, padx=10, pady=10)


    def calcular_imc(self):
        peso_str = self.entry_peso.get()
        altura_str= self.entry_altura.get()

        if not peso_str.strip() or not altura_str.strip():
            messagebox.showwarning("Erro","Dados Inválidos")
            return

        try:
            peso = float(peso_str.replace(",","."))
            altura = float(altura_str.replace(",","."))
        except ValueError:
            messagebox.showerror("Erro", "Digite apenas números!")
            return
        
        if peso <= 0 or altura <= 0:
            messagebox.showerror("Erro!", "O peso e altura não podem ser negativos!")
            return

        imc = peso/altura**2
        
        if imc < 18.5:
            classificação = "Abaixo do peso"
        elif imc > 18.5 and imc < 24.9:
            classificação = "Peso normal"
        elif imc > 25 and imc < 29.9:
            classificação = "Sobrepeso"
        else:
            classificação = "Obesidade"

        self.rotulo_resultado.config(text=f"IMC: {imc:.2f}, {classificação}")

    def limpar(self):
        self.entry_peso.delete(0, tk.END)
        self.entry_altura.delete(0, tk.END)
        self.rotulo_resultado.config(text="IMC:")
         
        

       

            

janela = Janela()
janela.mainloop()
        
        