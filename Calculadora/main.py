# importando o tkinter e ttk para criar a interface gráfica
from tkinter import *
from tkinter import ttk

#Paleta de cores
cor_pr = "#3b3b3b" # preto
cor_br = "#feffff" # branco
cor_lar = "#fcba03" # laranja
cor_ci = "#b0a892" # cinza



# CRIANDO A JANELA PRINCIPAL DA CALCULADORA
# a função Tk() é usada para criar a janela principal da calculadora. A janela é armazenada na variável "janela", que é usada para configurar as propriedades da janela, como o título, o tamanho e a cor de fundo. A janela é a base para a construção da interface gráfica da calculadora, onde serão adicionados os frames, os botões e os labels para exibir os resultados.
janela = Tk()

# definindo o título da janela
janela.title("Calculadora de IMC")

# definindo o tamanho da janela primeiro vem a largura e depois a altura
janela.geometry("235x318")

janela.config(bg=cor_br)
# criando um frame para a tela da calculadora, onde será exibido o resultado do cálculo do IMC e as mensagens de erro caso o usuário digite um valor inválido. O frame tem uma largura de 235 pixels, uma altura de 50 pixels e um fundo preto. O frame é posicionado na primeira linha e primeira coluna da grade da janela.
frame_tela = Frame(janela, width=235, height=50, bg=cor_pr)
frame_tela.grid(row=0, column=0)

frame_corpo = Frame(janela, width=235, height=268, bg=cor_ci)
frame_corpo.grid(row=1, column=0)


todos_valores = ''

#criando uma variável para armazenar o valor que será exibido na tela da calculadora. A variável é do tipo StringVar, que é uma classe do tkinter que permite criar variáveis de string que podem ser atualizadas dinamicamente. A variável é usada para armazenar o valor que o usuário digita na calculadora e para exibir esse valor na tela da calculadora.
valor_texto = StringVar()

#CRIANDO A TELA DE RESULTADOS

def entrar_valores(event):

    global todos_valores
    todos_valores =todos_valores + str(event)

    #passando o resultado para a tela
    valor_texto.set(todos_valores)

# CRIANDO A FUNÇÃO PARA CALCULAR

def calcular():
    global todos_valores
    resultado = eval(todos_valores)
    
    valor_texto.set(str(resultado))


#CRIANDO A FUNÇÃO PARA LIMPAR A TELA
# a função limpar_tela é responsável por limpar a tela da calculadora, ou seja, apagar o valor que está sendo exibido na tela. A função é chamada quando o usuário clica no botão "C" da calculadora. A função limpa a variável todos_valores, que armazena o valor que o usuário digitou, e atualiza a variável valor_texto para exibir uma string vazia na tela da calculadora.
def limpar_tela():
    global todos_valores
    todos_valores = ''
    valor_texto.set("")

#criando um label para exibir o valor que o usuário digita na calculadora. O label é criado dentro do frame_tela e tem uma largura de 16 caracteres, uma altura de 2 linhas, um preenchimento horizontal de 7 pixels, um estilo de borda plano, um alinhamento à direita, uma justificação à direita, um fundo preto, uma cor de texto branca e uma fonte "Ivy" com tamanho 18. O label é posicionado na coordenada (0, 0) dentro do frame_tela.
app_label = Label(frame_tela, textvariable=valor_texto, width=16, height=2, padx=7, relief=FLAT, anchor="e", justify=RIGHT, bg=cor_pr, fg=cor_br, font="Ivy 18")
app_label.place(x=0, y=0)


#CRIANDO OS BOTÕES

# os botões são criados dentro do frame_corpo e cada botão tem uma função associada a ele. O botão "C" chama a função limpar_tela, o botão "%" chama a função entrar_valores com o argumento "%", o botão "/" chama a função entrar_valores com o argumento "/", e assim por diante. Cada botão tem uma largura de 5 caracteres, uma altura de 2 linhas, um fundo cinza, uma cor de texto branca, uma fonte "Ivy" com tamanho 13 e um estilo de borda levantado. Os botões são posicionados em coordenadas específicas dentro do frame_corpo para criar a disposição típica de uma calculadora. O botão "0" tem uma largura de 11 caracteres para ocupar o espaço de dois botões, e o botão "=" tem um fundo laranja para destacá-lo dos outros botões.
b_1= Button(frame_corpo, command= lambda: limpar_tela(), text="C", width=11, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_1.place(x=0, y=0)
b_2= Button(frame_corpo, command= lambda: entrar_valores('%'), text="%", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_2.place(x=118, y=0)
b_3= Button(frame_corpo, command= lambda: entrar_valores('/'), text="/", width=5, height=2, bg=cor_lar, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_3.place(x=177, y=0)

b_4= Button(frame_corpo, command= lambda: entrar_valores('7'), text="7", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_4.place(x=0, y=52)
b_5= Button(frame_corpo, command= lambda: entrar_valores('8'), text="8", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_5.place(x=59, y=52)
b_6= Button(frame_corpo, command= lambda: entrar_valores('9'), text="9", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_6.place(x=118, y=52)
b_7= Button(frame_corpo, command= lambda: entrar_valores('*'), text="*", width=5, height=2, bg=cor_lar, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_7.place(x=177, y=52)

b_8= Button(frame_corpo, command= lambda: entrar_valores('4'), text="4", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_8.place(x=0, y=104)
b_9= Button(frame_corpo, command= lambda: entrar_valores('5'), text="5", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_9.place(x=59, y=104)
b_10= Button(frame_corpo, command= lambda: entrar_valores('6'), text="6", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_10.place(x=118, y=104)
b_11= Button(frame_corpo, command= lambda: entrar_valores('-'), text="-", width=5, height=2, bg=cor_lar, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_11.place(x=177, y=104)

b_12= Button(frame_corpo, command= lambda: entrar_valores('1'), text="1", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_12.place(x=0, y=156)
b_13= Button(frame_corpo, command= lambda: entrar_valores('2'), text="2", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_13.place(x=59, y=156)
b_14= Button(frame_corpo, command= lambda: entrar_valores('3'), text="3", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_14.place(x=118, y=156)
b_15= Button(frame_corpo, command= lambda: entrar_valores('+'), text="+", width=5, height=2, bg=cor_lar, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_15.place(x=177, y=156)

b_16= Button(frame_corpo, command= lambda: entrar_valores('0'), text="0", width=11, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_16.place(x=0, y=208)
b_17= Button(frame_corpo, command= lambda: entrar_valores('.'), text=".", width=5, height=2, bg=cor_pr, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_17.place(x=118, y=208)
b_18= Button(frame_corpo, command= lambda: calcular(), text="=", width=5, height=2, bg=cor_lar, fg=cor_br, font="Ivy 13 bold", relief=RAISED, overrelief=RIDGE)
b_18.place(x=177, y=208)


# iniciando o loop da janela para exibir a interface gráfica e permitir que o usuário interaja com ela. O método mainloop() é chamado para iniciar o loop de eventos da janela, que mantém a janela aberta e responde às ações do usuário, como cliques nos botões e digitação na tela da calculadora.
janela.mainloop() 