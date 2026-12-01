import tkinter as tk
from tkinter import ttk

class AppAnotar:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Anotações")
        self.janela.geometry("420x340")

        self.texto = tk.Text(janela, height=15)
        self.texto.pack()

        self.janela.bind("<Control-a>", self.selecionar)
        self.janela.bind("<Control-l>", self.apagar)
        self.janela.bind("<Control-q>", self.fechar_janela)
        self.janela.bind("<KeyRelease>", self.contagem_caracteres)

        self.label_contagem = ttk.Label(janela, text="Caracteres:", font=("Arial", 8))
        self.label_contagem.pack()  

    def selecionar(self, event=None):
        self.texto.tag_add(tk.SEL,"0.0", tk.END)

    def apagar(self, event=None):
        self.texto.delete("0.0", tk.END)

    def fechar_janela(self, event=None):
        self.janela.destroy()

    def contagem_caracteres(self, event=None):
        texto = self.texto.get("0.0", "end-1c")
        caracteres = len(texto)

        self.label_contagem.config(text=f"Caracteres: {caracteres}")



janela = tk.Tk()
app = AppAnotar(janela)
janela.mainloop()