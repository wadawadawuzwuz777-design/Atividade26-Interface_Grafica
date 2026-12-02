import tkinter as tk
from tkinter import messagebox

def entrar():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    if not usuario or not senha:
        messagebox.showwarning("Atenção", "Preencha todos os campos")
    elif usuario == "aluno" and senha == "alu@123":
        messagebox.showinfo("Login", "Bem-vindo(a), aluno!")
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos")

def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)

janela = tk.Tk()
janela.title("Tela de login")
janela.config(bg = "white")
janela.geometry("320x150")
janela.resizable(False, False)

tk.Label(janela, text = "Usuário:", bg = "white", fg = "black").grid(row = 0, column = 0, padx = 10, pady = 12, sticky = "e")
entrada_usuario = tk.Entry(janela)
entrada_usuario.grid(row = 0, column = 1, padx = 10, pady = 12)

tk.Label(janela, text = "Senha:", bg = "white", fg = "black").grid(row = 1, column = 0, padx = 10, pady = 8, sticky = "e")
entrada_senha = tk.Entry(janela, show = "*")
entrada_senha.grid(row = 1, column = 1, padx = 10, pady = 8)

tk.Button(janela, text = "Entrar", command = entrar).grid(row = 2, column = 0, pady = 12)
tk.Button(janela, text = "Limpar", command = limpar).grid(row = 2, column = 1, pady = 12)

janela.mainloop()
