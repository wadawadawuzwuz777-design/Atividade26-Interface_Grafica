import tkinter as tk
from tkinter import messagebox

def contar_palavras():
    conteudo = area.get("1.0", "end-1c")
    if not conteudo.strip():
        messagebox.showwarning("Atenção", "Não há nada escrito.")
        return
    palavras = len(conteudo.split())
    caracteres = len(conteudo)
    messagebox.showinfo("Contagem", f"Palavras: {palavras}\nCaracteres: {caracteres}")

def maiusculas():
    conteudo = area.get("1.0", "end-1c")
    if not conteudo.strip():
        messagebox.showwarning("Atenção", "Não há nada escrito.")
        return
    area.delete("1.0", tk.END)
    area.insert("1.0", conteudo.upper())

def limpar():
    if messagebox.askyesno("Confirmar", "Deseja apagar todo o texto?"):
        area.delete("1.0", tk.END)

def sair():
    if messagebox.askyesno("Sair", "Deseja fechar o programa?"):
        janela.destroy()

janela = tk.Tk()
janela.title("Bloco de notas")
janela.config(bg = "white")
janela.geometry("520x380")
janela.resizable(False, False)

area = tk.Text(janela, width = 50, height = 12)
area.pack(padx = 10, pady = 10)

tk.Button(janela, text = "Contar palavras", command = contar_palavras).pack(pady = 3)
tk.Button(janela, text = "Maiúsculas", command = maiusculas).pack(pady = 3)
tk.Button(janela, text = "Limpar", command = limpar).pack(pady = 3)
tk.Button(janela, text = "Sair", command = sair).pack(pady = 3)

janela.mainloop()
