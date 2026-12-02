import tkinter as tk
from tkinter import messagebox

def converter():
    try:
        celsius = float(entrada.get().replace(",", "."))
        fahrenheit = celsius * 9 / 5 + 32
        resultado.config(text = f"{celsius:.1f} °C = {fahrenheit:.1f} °F")
    except ValueError:
        messagebox.showerror("Erro", "Digite uma temperatura válida.")

def limpar():
    entrada.delete(0, tk.END)
    resultado.config(text = "")

janela = tk.Tk()
janela.title("Conversor de temperatura")
janela.config(bg = "white")
janela.geometry("350x150")
janela.resizable(False, False)

tk.Label(janela, text = "Celsius:", font = ("Arial", 20, "bold"), bg = "white", fg = "black").grid(row = 0, column = 0, padx = 10, pady = 12)
entrada = tk.Entry(janela)
entrada.grid(row = 0, column = 1, padx = 10, pady = 12)

tk.Button(janela, text = "Converter", command = converter).grid(row = 1, column = 0, padx = 10, pady = 8)
tk.Button(janela, text = "Limpar", command = limpar).grid(row = 1, column = 1, padx = 10, pady = 8)

resultado = tk.Label(janela, text = "", font = ("Arial", 12), bg = "white", fg = "black")
resultado.grid(row = 2, column = 0, columnspan = 2, pady = 10)

janela.mainloop()
