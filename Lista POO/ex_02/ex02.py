import tkinter as tk
from tkinter import ttk, messagebox

class AppConversor:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Conversor de Temperatura")
        self.janela.geometry("340x200")

        self.rotulo_temperatura = ttk.Label(janela, text="Temperatura:", font=("Arial", 14))
        self.rotulo_temperatura.grid(row=0, column=0, padx=10, pady=10)

        self.entry_temperatura = ttk.Entry(janela, width=5)
        self.entry_temperatura.grid(row=0, column=1, padx=10, pady=10)

        self.direcao = tk.StringVar(janela, value="C_F")

        self.cel_fah = ttk.Radiobutton(janela, text="Celsius -> Fahrenheit", variable=self.direcao, value="C_F")
        self.cel_fah.grid(row=1, column= 0, padx=10,pady=2)

        self.fah_cel = ttk.Radiobutton(janela, text="Fahrenheit -> Celsius", variable=self.direcao, value="F_C")
        self.fah_cel.grid(row=2, column=0, padx=10,pady=2)

        self.botao_converter = ttk.Button(janela, text="Converter", command=self.converter_temperatura)
        self.botao_converter.grid(row=0, column=2, padx=10, pady=10)

        self.rotulo_resultado = ttk.Label(janela, text="Resultado:")
        self.rotulo_resultado.grid(row=3,column=0,padx=10,pady=10)

        self.botao_limpar = ttk.Button(janela, text="Limpar", command=self.limpar)
        self.botao_limpar.grid(row=1, column=2, padx=10, pady=10)


    def converter_temperatura(self):
        temperatura_str = self.entry_temperatura.get()

        if not temperatura_str.strip():
            messagebox.showwarning("Erro", "Valor inválido")
            return

        try:
            temperatura = float(temperatura_str.replace(",", "."))
        except ValueError:
            messagebox.showwarning("Erro", "Digite apenas números")
            return

        c_f =  temperatura * 9/5 + 32
        f_c =  (temperatura - 32)*5/9

        if self.direcao.get() == "C_F":
            self.rotulo_resultado.config(text=f"Resultado: {c_f:.2f} °F")
        else:
            self.rotulo_resultado.config(text=f"Resultado: {f_c:.2f} °C")
        
    def limpar(self):
        self.entry_temperatura.delete(0, tk.END)
        self.rotulo_resultado.config(text="Resultado:")



janela = tk.Tk()
app = AppConversor(janela)
janela.mainloop()