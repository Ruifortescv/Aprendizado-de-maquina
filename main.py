import tkinter as tk
import tela
import random
import time
import copy

# =========================
# GRAFO DE TRANSIÇÕES
# =========================
grafo_estados = [
    [1,10],[0,11,2],[1,12,3],[2,13,4],[3,14,5],[4,15,6],[5,16,7],[6,17,8],[7,18,9],[8,19],
    [0,11,20],[10,1,12,21],[11,13,2,22],[12,14,3,23],[13,15,4,24],[14,16,5,25],[15,17,6,26],
    [16,18,7,27],[17,19,8,28],[9,29,18],
    # resto igual...
]
matriz_valores = copy.deepcopy(grafo_estados)

# =========================
# INTERFACE
# =========================
root = tk.Tk()

largura_canvas = 500
altura_canvas = 500

canvas = tk.Canvas(root, width=largura_canvas, height=altura_canvas)
canvas.grid()

# POSIÇÃO INICIAL DO AGENTE
x1, y1 = 9, 45
x2, y2 = 43, 4

agente = canvas.create_rectangle(x1, y1, x2, y2, fill="black")

# =========================
# MOVIMENTO MANUAL
# =========================
def controlar_teclado(event):
    dx, dy = 0, 0

    if event.char == "a":
        dx = -51
    elif event.char == "d":
        dx = 51
    elif event.char == "w":
        dy = -51
    elif event.char == "s":
        dy = 51

    canvas.move(agente, dx, dy)

# =========================
# MOVIMENTO AUTOMÁTICO GRID
# =========================
def mover_direita(passos, incremento_linha):
    dx, dy = passos, 0
    x1, y1, x2, y2 = canvas.coords(agente)

    if x2 > 469:
        canvas.coords(agente, 9, 45 + incremento_linha, 43, 4 + incremento_linha)
    else:
        canvas.move(agente, dx, dy)

# =========================
# INICIALIZAÇÃO DO AMBIENTE
# =========================
tela.ambienteJogo(root)

# =========================
# CRIAÇÃO DOS ESTADOS
# =========================
estados = []
estado_temp = []

incremento_linha = 0
passo = 50

while True:
    mover_direita(passo, incremento_linha)

    x1, y1, x2, y2 = canvas.coords(agente)

    estado_temp.extend([x1, y1, x2, y2, -0.1, -0.1])
    estados.append(estado_temp.copy())
    estado_temp.clear()

    if x2 > 469:
        incremento_linha += 50
        if incremento_linha > 450:
            break

    root.after(200)
    root.update()

# ESTADO INICIAL
estado_inicial = [9, 45, 43, 4, -0.1, -0.1]
estados.insert(0, estado_inicial)

# ESTADO FINAL (recompensa positiva)
estados[99][4] = 1
estados[99][5] = 1

# =========================
# ADICIONAR TRANSIÇÕES
# =========================
for i in range(100):
    estados[i].append(grafo_estados[i])

transicoes = [estado[6] for estado in estados]

# =========================
# VALUE ITERATION
# =========================
recompensas = []
iteracoes = 0

while iteracoes < 100:
    for i in range(100):
        vizinhos = transicoes[i]
        valores_vizinhos = []

        for vizinho in vizinhos:
            valores_vizinhos.append(estados[vizinho][5])

        melhor_valor = max(valores_vizinhos)
        recompensas.append(estados[i][4] + melhor_valor)

    for i in range(99):
        estados[i][5] = recompensas[i]

    recompensas.clear()
    iteracoes += 1

# =========================
# EXECUTAR MELHOR CAMINHO
# =========================
estado_atual = 0

while True:
    vizinhos = transicoes[estado_atual]
    melhor_valor = -999
    proximo_estado = estado_atual

    for v in vizinhos:
        if estados[v][5] > melhor_valor:
            melhor_valor = estados[v][5]
            proximo_estado = v

    estado_atual = proximo_estado

    x1, y1, x2, y2 = estados[estado_atual][:4]
    canvas.coords(agente, x1, y1, x2, y2)

    if estado_atual == 98:
        break

    root.after(400)
    root.update()

# FINAL
canvas.coords(agente, 459, 454, 493, 495)

root.bind("<Key>", controlar_teclado)
root.mainloop()