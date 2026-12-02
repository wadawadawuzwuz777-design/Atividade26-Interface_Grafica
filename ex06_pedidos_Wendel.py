import tkinter as tk
from tkinter import messagebox

def calcular():
    total = 0
    quantidade = 0

    if hamburguer.get():
        total += 18
        quantidade += 1
    if batata.get():
        total += 10
        quantidade += 1
    if refrigerante.get():
        total += 6
        quantidade += 1
    if suco.get():
        total += 7
        quantidade += 1

    if quantidade == 0:
        messagebox.showwarning("Atenção", "Selecione pelo menos um item.")
    else:
        resultado.config(text = f"Total: R$ {total:.2f}".replace(".", ","))

def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    resultado.config(text="Total: R$ 0,00")

janela = tk.Tk()
janela.title("Pedido de lanchonete")
janela.geometry("300x280")
janela.resizable(False, False)

hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()

tk.Label(janela, text = "Escolha seu pedido", font = ("Arial", 14, "bold")).pack(pady = 10)
tk.Checkbutton(janela, text = "Hambúrguer - R$ 18,00", variable = hamburguer).pack(anchor = "w", padx = 35)
tk.Checkbutton(janela, text = "Batata frita - R$ 10,00", variable = batata).pack(anchor = "w", padx = 35)
tk.Checkbutton(janela, text = "Refrigerante - R$ 6,00", variable = refrigerante).pack(anchor = "w", padx = 35)
tk.Checkbutton(janela, text = "Suco - R$ 7,00", variable = suco).pack(anchor = "w", padx = 35)

tk.Button(janela, text = "Calcular total", command = calcular).pack(pady = 8)
resultado = tk.Label(janela, text = "Total: R$ 0,00", font = ("Arial", 12, "bold"))
resultado.pack()
tk.Button(janela, text = "Novo pedido", command = novo_pedido).pack(pady = 8)

janela.mainloop()
