# -*- coding: utf-8 -*-
"""
O universo da Liga Sudoers, gerado de forma DETERMINISTICA.

A Liga e um e-commerce que entrega em SP, MG e RJ. Aqui geramos os pedidos
que ela quer tirar do servidor da sala ao lado e levar para a nuvem.

Semente fixa e data de referencia fixa (2026-11-30): o arquivo sai IGUAL em
qualquer maquina. Nada de now()/today(). A saida vai para dados/.

    python -m gerador.liga_cloud_gen
"""
import csv
import datetime
import os
import random

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")

SEMENTE = 42
DATA_REF = datetime.date(2026, 11, 30)   # o "hoje" dos dados
DIAS = 180
N_PEDIDOS = 20000
N_CLIENTES = 2000

# A Liga entrega em tres estados. Pesos fixos: SP concentra a operacao.
UFS = [("SP", 60), ("MG", 25), ("RJ", 15)]
CATEGORIAS = ["eletronicos", "livros", "casa", "moda", "games", "mercado"]
STATUS = [("entregue", 82), ("em_transito", 12), ("cancelado", 6)]


def _escolher(rnd, pesos):
    total = sum(p for _, p in pesos)
    sorteio = rnd.randint(1, total)
    acc = 0
    for valor, peso in pesos:
        acc += peso
        if sorteio <= acc:
            return valor
    return pesos[-1][0]


def gerar():
    rnd = random.Random(SEMENTE)
    os.makedirs(DADOS, exist_ok=True)

    linhas = []
    for id_pedido in range(1, N_PEDIDOS + 1):
        dia = rnd.randint(0, DIAS - 1)
        dt = DATA_REF - datetime.timedelta(days=DIAS - 1 - dia)
        uf = _escolher(rnd, UFS)
        categoria = CATEGORIAS[rnd.randrange(len(CATEGORIAS))]
        cliente_id = rnd.randint(1, N_CLIENTES)
        valor = round(rnd.uniform(20.0, 1500.0), 2)
        status = _escolher(rnd, STATUS)
        linhas.append((id_pedido, dt.isoformat(), uf, categoria, cliente_id, valor, status))

    # ordem fixa por id_pedido: o CSV sai byte a byte igual em qualquer maquina
    linhas.sort(key=lambda x: x[0])
    caminho = os.path.join(DADOS, "pedidos.csv")
    with open(caminho, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id_pedido", "dt_pedido", "uf", "categoria",
                    "cliente_id", "valor_total", "status"])
        w.writerows(linhas)
    return caminho, len(linhas)


if __name__ == "__main__":
    caminho, n = gerar()
    print("%s: %d pedidos (semente %d, referencia %s)" % (caminho, n, SEMENTE, DATA_REF))
