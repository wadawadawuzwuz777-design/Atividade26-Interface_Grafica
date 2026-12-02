import tkinter as tk

def atualizar():
    cor_atual = cor.get()
    tamanho_atual = tamanho.get()
    janela.config(bg=cor_atual)
    texto.config(bg=cor_atual, font=("Arial", tamanho_atual))
    escolha.config(text = f"Cor: {cor_atual}  |  Letra: {tamanho_atual}", bg = cor_atual)

def restaurar():
    cor.set("lightblue")
    tamanho.set(16)
    atualizar()

janela = tk.Tk()
janela.title("Mudando o visual")
janela.geometry("390x370")
janela.resizable(False, False)

cor = tk.StringVar(value="lightblue")
tamanho = tk.IntVar(value=16)

texto = tk.Label(janela, text = "Este é o meu texto", bg = "lightblue", font=("Arial", 16))
texto.pack(pady = 12)

tk.Label(janela, text = "Cor de fundo").pack()
for nome, valor in [("Azul claro", "lightblue"), ("Verde claro", "lightgreen"),
                    ("Amarelo", "lightyellow"), ("Rosa", "pink")]:
    tk.Radiobutton(janela, text = nome, variable = cor, value = valor,
                   command = atualizar).pack()

tk.Label(janela, text = "Tamanho da letra").pack(pady = (8, 0))
for nome, valor in [("Pequena (12)", 12), ("Média (16)", 16), ("Grande (22)", 22)]:
    tk.Radiobutton(janela, text = nome, variable = tamanho, value = valor,
                   command = atualizar).pack()

escolha = tk.Label(janela, text = "Cor: lightblue  |  Letra: 16", bg = "lightblue")
escolha.pack(pady = 8)
tk.Button(janela, text = "Restaurar", command = restaurar).pack()

janela.mainloop()
