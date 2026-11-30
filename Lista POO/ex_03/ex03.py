import tkinter as tk
from tkinter import ttk

#O label de status só aparece quando o o usuário tenta diminuir quando o contador é 0 e é preciso aumentar a janela pra visualizar a mensagem.

class AppContador:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Contador")
        self.janela.geometry("280x180")
        self.janela.bind("<Up>", self.aumentar)
        self.janela.bind("<Down>", self.diminuir)
        self.contador = 0

        self.rotulo_valor = ttk.Label(janela, text="Valor atual: 0", font=("Arial", 14))
        self.rotulo_valor.pack()

        self.botao_aumentar = ttk.Button(janela, text="+1", command=self.aumentar)
        self.botao_aumentar.pack(pady=10)

        self.botao_diminuir = ttk.Button(janela, text="-1", command=self.diminuir)
        self.botao_diminuir.pack(pady=10)

        self.botao_zerar = ttk.Button(janela, text="Zerar", command=self.zerar)
        self.botao_zerar.pack(pady=10)

    def aumentar(self, event=None):
        self.contador +=1
        self.rotulo_valor.config(text=f"Valor atual: {self.contador}")
        

    def diminuir(self, event=None):
        if self.contador > 0:
            self.contador -=1
            self.rotulo_valor.config(text=f"Valor atual: {self.contador}")
        else:
             
            self.rotulo_status = ttk.Label(janela, text="Status: Valor mínimo atingido", font=("Arial", 14))
            self.rotulo_status.pack(pady=10)
    

    def zerar(self):
        self.contador = 0
        self.rotulo_valor.config(text=f"Valor atual: {self.contador}")
        


    
janela = tk.Tk()
app = AppContador(janela)
janela.mainloop()