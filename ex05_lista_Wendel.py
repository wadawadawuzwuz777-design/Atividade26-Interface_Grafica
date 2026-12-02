import tkinter as tk
from tkinter import messagebox

def atualizar_total():
    total.config(text = f"Itens: {lista.size()}", font = ("Arial", 15, "bold"), bg = "yellow", fg = "black")

def adicionar():
    item = entrada.get().strip()
    if not item:
        messagebox.showwarning("Atenção", "Digite um item antes de adicionar.")
        return
    lista.insert(tk.END, item)
    entrada.delete(0, tk.END)
    atualizar_total()

def remover():
    selecionado = lista.curselection()
    if not selecionado:
        messagebox.showinfo("Lista", "Selecione um item para remover.")
        return
    lista.delete(selecionado[0])
    atualizar_total()

def limpar():
    if messagebox.askyesno("Confirmar", "Deseja apagar todos os itens?"):
        lista.delete(0, tk.END)
        atualizar_total()

janela = tk.Tk()
janela.title("Lista de compras")
janela.config(bg = "yellow")
janela.geometry("300x400")
janela.resizable(False, False)

tk.Label(janela, text = "Item:", font = ("Arial", 10, "bold"), bg = "yellow", fg = "black").pack(pady = (12, 3))
entrada = tk.Entry(janela, width = 30)
entrada.pack()
tk.Button(janela, text = "Adicionar", command = adicionar, font = ("Arial", 10, "bold"), bg = "yellow", fg = "black").pack(pady = 6)

lista = tk.Listbox(janela, width = 38, height = 10, exportselection=False)
lista.pack(pady = 8)

tk.Button(janela, text = "Remover selecionado", command = remover, font = ("Arial", 10, "bold"), bg = "yellow", fg = "black").pack(pady = 3)
tk.Button(janela, text = "Limpar lista", command = limpar, font = ("Arial", 10, "bold"), bg = "yellow", fg = "black").pack(pady = 3)
total = tk.Label(janela, text = "Itens: 0", font = ("Arial", 15, "bold"), bg = "yellow", fg = "black")
total.pack(pady = 8)

janela.mainloop()
