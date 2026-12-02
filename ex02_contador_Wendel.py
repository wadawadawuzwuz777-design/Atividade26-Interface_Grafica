import tkinter as tk
from tkinter import messagebox

i = 0

def aumentar():
    global i
    i = i + 1
    atualizar_label()

def diminuir():
    global i
    if i > 0:
        i = i - 1
    else:
        i = 0
    atualizar_label()

def zerar():
    global i
    i = 0
    atualizar_label()

def atualizar_label():
    label.config(text="cliques: " + str(i))
    if i < 10:
        label.config(fg = "black")
    elif i == 10:
        label.config(fg = "red")
        messagebox.showinfo("Aviso", "Você chegou a 10 cliques!")
    else:
        label.config(fg = "red")

janela = tk.Tk()
janela.title("Contador de cliques")
janela.config(bg = "white")
janela.geometry("500x150")
janela.resizable(False, False)

tk.Label(janela, text = "Contador de cliques", font = ("Arial", 20, "bold"), bg = "white", fg = "black").place(x = 75, y = 20)
label = tk.Label(janela, text = "cliques: 0", font = ("Arial", 19), bg = "white", fg = "black")
label.place(x = 77, y = 50)

tk.Button(janela, text="+1", command = aumentar).place(x = 80, y = 100)
tk.Button(janela, text="-1", command = diminuir).place(x = 107, y = 100)
tk.Button(janela, text="Zerar", command = zerar).place(x = 131, y = 100)

janela.mainloop()