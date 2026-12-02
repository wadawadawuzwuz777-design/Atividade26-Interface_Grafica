import tkinter as tk
from tkinter import messagebox

def ler_numeros():
    try:
        numero1 = float(entrada1.get().replace(",", "."))
        numero2 = float(entrada2.get().replace(",", "."))
        return numero1, numero2
    except ValueError:
        messagebox.showerror("Erro", "Preencha os dois campos com números válidos.")
        return None

def calcular(operacao):
    numeros = ler_numeros()
    if numeros is None:
        return

    n1, n2 = numeros
    if operacao == "+":
        resultado = n1 + n2
    elif operacao == "-":
        resultado = n1 - n2
    elif operacao == "×":
        resultado = n1 * n2
    elif operacao == "÷":
        if n2 == 0:
            messagebox.showwarning("Atenção", "Não é possível dividir por zero.")
            return
        resultado = n1 / n2

    texto_resultado.config(text = f"Resultado: {resultado:g}")

def limpar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    texto_resultado.config(text = "Resultado:")

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("245x240")
janela.resizable(False, False)

tk.Label(janela, text = "Número 1").grid(row = 0, column = 0, padx = 10, pady = 10)
entrada1 = tk.Entry(janela)
entrada1.grid(row = 0, column = 1, padx = 10, pady = 10)

tk.Label(janela, text = "Número 2").grid(row = 1, column = 0, padx = 10, pady = 10)
entrada2 = tk.Entry(janela)
entrada2.grid(row = 1, column = 1, padx = 10, pady = 10)

frame_botoes = tk.Frame(janela)
frame_botoes.grid(row = 2, column = 0, columnspan = 2, pady = 10)
for simbolo in ["+", "-", "×", "÷"]:
    tk.Button(frame_botoes, text=simbolo, width = 5,
              command = lambda op = simbolo: calcular(op)).pack(side = "left", padx = 4)

frame_resultado = tk.Frame(janela)
frame_resultado.grid(row = 3, column = 0, columnspan = 2, pady = 8)
texto_resultado = tk.Label(frame_resultado, text = "Resultado:")
texto_resultado.pack()
tk.Button(frame_resultado, text = "Limpar", command = limpar).pack(pady = 5)

janela.mainloop()
