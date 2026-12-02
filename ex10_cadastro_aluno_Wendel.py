import tkinter as tk
from tkinter import ttk, messagebox

def validar():
    if not entrada_nome.get().strip():
        messagebox.showwarning("Atenção", "Preencha o nome completo.")
        return False
    if turma.get() == "":
        messagebox.showwarning("Atenção", "Escolha uma turma.")
        return False
    if periodo.get() == "":
        messagebox.showwarning("Atenção", "Escolha um período.")
        return False
    if not aceita_regras.get():
        messagebox.showwarning("Atenção", "É necessário aceitar as regras.")
        return False
    return True

def cadastrar():
    if not validar():
        return

    escolhidos = [nome for nome, variavel in interesses if variavel.get()]
    if not escolhidos:
        resumo_interesses = "Nenhum"
    else:
        resumo_interesses = ", ".join(escolhidos)

    resumo = (
        f"Nome: {entrada_nome.get().strip()}\\n"
        f"Turma: {turma.get()}\\n"
        f"Período: {periodo.get()}\\n"
        f"Interesses: {resumo_interesses}"
    )
    messagebox.showinfo("Cadastro realizado", resumo)

def limpar():
    entrada_nome.delete(0, tk.END)
    turma.set("")
    periodo.set("")
    for nome, variavel in interesses:
        variavel.set(False)
    aceita_regras.set(False)

def sair():
    if messagebox.askyesno("Sair", "Deseja fechar a janela?"):
        janela.destroy()

janela = tk.Tk()
janela.title("Ficha de cadastro de aluno")
janela.geometry("350x420")
janela.resizable(False, False)

tk.Label(janela, text = "Cadastro de aluno", font = ("Arial", 16, "bold")).grid(
    row = 0, column = 0, columnspan = 2, pady = 12
)

tk.Label(janela, text = "Nome completo:").grid(row = 1, column = 0, sticky = "e", padx = 8, pady = 6)
entrada_nome = tk.Entry(janela, width = 30)
entrada_nome.grid(row = 1, column = 1, sticky = "w", padx = 8, pady = 6)

tk.Label(janela, text = "Turma:").grid(row = 2, column = 0, sticky = "e", padx = 8, pady = 6)
turma = ttk.Combobox(janela, values = ["1MI", "1MA", "1ML"], state = "readonly", width = 27)
turma.grid(row = 2, column = 1, sticky = "w", padx = 8, pady = 6)

tk.Label(janela, text = "Período:").grid(row = 3, column = 0, sticky = "e", padx = 8, pady = 6)
periodo = tk.StringVar(value = "")
frame_periodo = tk.Frame(janela)
frame_periodo.grid(row = 3, column = 1, sticky = "w")
for opcao in ["Manhã", "Tarde", "Noite"]:
    tk.Radiobutton(frame_periodo, text = opcao, variable = periodo, value = opcao).pack(anchor = "w")

tk.Label(janela, text = "Interesses:").grid(row = 4, column = 0, sticky = "ne", padx = 8, pady = 6)
frame_interesses = tk.Frame(janela)
frame_interesses.grid(row = 4, column = 1, sticky = "w")
interesses = []
for nome in ["Programação", "Redes", "Design"]:
    variavel = tk.BooleanVar()
    interesses.append((nome, variavel))
    tk.Checkbutton(frame_interesses, text = nome, variable = variavel).pack(anchor = "w")

aceita_regras = tk.BooleanVar()
tk.Checkbutton(janela, text = "Li e aceito as regras", variable = aceita_regras).grid(
    row = 5, column = 0, columnspan = 2, pady = 12
)

tk.Button(janela, text = "Cadastrar", command = cadastrar, width = 12).grid(row = 7, column = 0, pady = 8)
tk.Button(janela, text = "Limpar", command = limpar, width = 12).grid(row = 7, column = 0, columnspan = 2, pady = 8)
tk.Button(janela, text = "Sair", command = sair, width = 12).grid(row = 8, column = 0, columnspan = 1, pady = 8)

janela.mainloop()