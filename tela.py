import  tkinter as tk

def ambienteJogo ( janela):
    " Linhas verticais  "

    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="0",y="0")
    
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="50",y="0")
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="100",y="0")
    
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="150",y="0")
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="200",y="0")
    
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="250",y="0")
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="300",y="0")
    
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="350",y="0")
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="400",y="0")
    
    
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="450",y="0")
    recta= tk.Frame(janela,width="6", height="500" , bg="black")
    recta.place(x="500",y="0")

    "  linhas horizontais "
    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="50")


    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="100")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="150")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="200")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="250")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="300")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="350")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="400")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="450")

    recta = tk.Frame(janela, width="500", height="6", bg="black")
    recta.place(x="0", y="500")


    recta = tk.Frame(janela, width="56", height="45", bg="blue")
    recta.place(x="457", y="457")




def robo(janela):


    recta = tk.Frame(janela, width="30", height="30", bg="red")
    recta.place(x="260", y="65")


    recta = tk.Frame(janela, width="30", height="30", bg="red")
    recta.place(x="260", y="115")


    recta = tk.Frame(janela, width="35", height="5", bg="black")
    recta.place(x="660", y="524")

    recta = tk.Frame(janela, width="5", height="35", bg="black")
    recta.place(x="672", y="510")


    recta = tk.Frame(janela, width="35", height="35", bg="black")
    recta.place(x="400", y="400")


    recta.bind()




def gora(x,r1,canvas):
    y =   0

    if x == 1:
        x = 51

    if x == 2:
        x = 51

    if x == 3:
        y = -51

    if x == 4:
        y = 51
    canvas.move(r1, x, y)

