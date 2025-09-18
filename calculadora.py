import tkinter as tk
import math

expressao = ""
memoria = 0.0

def atualizar_entrada():
    entrada_var.set(expressao)

def clicar(tecla):
    global expressao
    expressao += str(tecla)
    atualizar_entrada()

def calcular(event=None):  # event=None permite Enter do teclado
    global expressao
    try:
        resultado = eval(expressao.replace("^", "**"))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def limpar(event=None):
    global expressao
    expressao = ""
    atualizar_entrada()

def backspace(event=None):
    global expressao
    expressao = expressao[:-1]
    atualizar_entrada()

# Funções científicas
def raiz():
    global expressao
    try:
        resultado = math.sqrt(float(expressao))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def sen():
    global expressao
    try:
        resultado = math.sin(math.radians(float(expressao)))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def cos():
    global expressao
    try:
        resultado = math.cos(math.radians(float(expressao)))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def tan():
    global expressao
    try:
        resultado = math.tan(math.radians(float(expressao)))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def log10():
    global expressao
    try:
        resultado = math.log10(float(expressao))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

def ln():
    global expressao
    try:
        resultado = math.log(float(expressao))
        entrada_var.set(str(resultado))
        expressao = str(resultado)
    except:
        entrada_var.set("Erro")
        expressao = ""

# Memória
def memoria_adicionar():
    global memoria, expressao
    try:
        memoria += float(expressao)
        entrada_var.set(f"Memória = {memoria}")
    except:
        entrada_var.set("Erro")

def memoria_subtrair():
    global memoria, expressao
    try:
        memoria -= float(expressao)
        entrada_var.set(f"Memória = {memoria}")
    except:
        entrada_var.set("Erro")

def memoria_recall():
    global memoria, expressao
    expressao = str(memoria)
    atualizar_entrada()

def memoria_clear():
    global memoria
    memoria = 0.0
    entrada_var.set("Memória limpa")

# Interface Tkinter
janela = tk.Tk()
janela.title("Calculadora Científica")

entrada_var = tk.StringVar()
entrada = tk.Entry(janela, textvariable=entrada_var, font=("Arial", 16), bd=8, relief="ridge", justify="right")
entrada.grid(row=0, column=0, columnspan=6)

# Botões
botoes = [
    ("7",1,0),("8",1,1),("9",1,2),("/",1,3),("^",1,4),("√",1,5),
    ("4",2,0),("5",2,1),("6",2,2),("*",2,3),("-",2,4),("+",2,5),
    ("1",3,0),("2",3,1),("3",3,2),("0",3,3),(".",3,4),("=",3,5),
    ("sen",4,0),("cos",4,1),("tan",4,2),("log",4,3),("ln",4,4),("C",4,5),
    ("M+",5,0),("M-",5,1),("MR",5,2),("MC",5,3)
]

for (txt, r, c) in botoes:
    if txt == "=":
        tk.Button(janela, text=txt, width=5, height=2, command=calcular).grid(row=r, column=c)
    elif txt == "C":
        tk.Button(janela, text=txt, width=5, height=2, command=limpar).grid(row=r, column=c)
    elif txt == "√":
        tk.Button(janela, text=txt, width=5, height=2, command=raiz).grid(row=r, column=c)
    elif txt == "sen":
        tk.Button(janela, text=txt, width=5, height=2, command=sen).grid(row=r, column=c)
    elif txt == "cos":
        tk.Button(janela, text=txt, width=5, height=2, command=cos).grid(row=r, column=c)
    elif txt == "tan":
        tk.Button(janela, text=txt, width=5, height=2, command=tan).grid(row=r, column=c)
    elif txt == "log":
        tk.Button(janela, text=txt, width=5, height=2, command=log10).grid(row=r, column=c)
    elif txt == "ln":
        tk.Button(janela, text=txt, width=5, height=2, command=ln).grid(row=r, column=c)
    elif txt == "M+":
        tk.Button(janela, text=txt, width=5, height=2, command=memoria_adicionar).grid(row=r, column=c)
    elif txt == "M-":
        tk.Button(janela, text=txt, width=5, height=2, command=memoria_subtrair).grid(row=r, column=c)
    elif txt == "MR":
        tk.Button(janela, text=txt, width=5, height=2, command=memoria_recall).grid(row=r, column=c)
    elif txt == "MC":
        tk.Button(janela, text=txt, width=5, height=2, command=memoria_clear).grid(row=r, column=c)
    else:
        tk.Button(janela, text=txt, width=5, height=2, command=lambda t=txt: clicar(t)).grid(row=r, column=c)

# --- Atalhos de Teclado ---
janela.bind("<Return>", calcular)     # Enter = calcular
janela.bind("<BackSpace>", backspace) # Backspace = apagar último
janela.bind("<Escape>", limpar)       # Esc = limpar tudo

# Digitar números e operadores direto no teclado
def teclado(event):
    global expressao
    if event.char.isdigit() or event.char in "+-*/.^":
        expressao += event.char
        atualizar_entrada()

janela.bind("<Key>", teclado)

janela.mainloop()
