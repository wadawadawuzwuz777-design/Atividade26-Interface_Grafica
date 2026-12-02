import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de visita")
janela.config(bg = "black")
janela.geometry("400x155")
janela.resizable(False, False)
tk.Label(janela, text = "Wendel Vieira dos Anjos", font = ("Arial", 20, "bold"), bg = "black", fg = "white").place(x = 10, y = 10)
tk.Label(janela, text = "Informática", font = ("Arial", 19), bg = "black", fg = "white").place(x = 12, y = 40)
tk.Label(janela, text = "Etec Alberto Santos Dumont", font = ("Arial", 18), bg = "black", fg = "red").place(x = 12, y = 70)

tk.Button(janela, text = "Fechar", command = janela.destroy).place(x = 10, y = 120)

janela.mainloop()