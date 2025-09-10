import customtkinter as ctk

def calcular():
    num1 = float(campo1.get())
    num2 = float(campo2.get())
    op = operacao.get()

    if op == "Adição":
        resultado = num1 + num2
    elif op == "Subtração":
        resultado = num1 - num2
    elif op == "Divisão":
        resultado = num1 / num2
    elif op == "Multiplicação":
        resultado = num1 * num2
    print(resultado)
    


# Criação Janela
janela = ctk.CTk()
janela.title("Calculadora")
janela.geometry("300x300")

# Criação Elementos
label_num1 = ctk.CTkLabel(janela, text="Primeiro Número: ")
label_num1.pack()

campo1 = ctk.CTkEntry(janela)
campo1.pack()

label_num2 = ctk.CTkLabel(janela, text="Segundo Número: ")
label_num2.pack()

campo2 = ctk.CTkEntry(janela)
campo2.pack()

label_operacao = ctk.CTkLabel(janela, text="Operação: ")
label_operacao.pack()

operacao = ctk.CTkOptionMenu(janela, values=["Adição","Subtração","Divisão","Multiplicação"])
operacao.pack()

botao_calcular = ctk.CTkButton(janela, text="Calcular", command=calcular)
botao_calcular.pack(pady=10)










janela.mainloop()
