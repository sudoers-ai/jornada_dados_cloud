# -*- coding: utf-8 -*-
"""
Extensao do universo Liga Sudoers para a disciplina de Fundamentos de cloud
(curso "cloud").

A partir da familia 2027.1, os dados NAO sao mais inventados aqui: eles vem
do MOMENTO da Liga Sudoers (universo v1, semente 42), o MESMO universo de
todas as disciplinas. Esta disciplina usa o momento de volume
`v1-crescimento-2026-12` (a loja que cresceu) e trabalha com um RECORTE dos
primeiros 20.000 pedidos (ids 1..20000): cabe num notebook de 2 GB e mantem o
numero que a trilha e os chamados citam.

Esta extensao monta a VISAO ACHATADA que o curso usa para o data lake (uma
linha por pedido), derivando tudo do momento de forma deterministica. Nenhuma
linha do momento e alterada: tudo e lido e derivado.

Colunas do momento usadas (schema liga, universo/*.csv):
  - universo/pedidos.csv   id, id_pessoa, dt_venda, valor_total (e demais)
  - universo/pessoas.csv   id, ..., uf (coluna 8): o estado do cliente (SP/MG/RJ)
  - universo/itens_pedidos.csv  id_pedido, id_produto, categoria, ..., valor_total

So UMA coluna nao existe no universo e e sorteada aqui, com semente propria
(derivada de 42 e do nome "cloud"):

  - status  entregue, em_transito ou cancelado (o estado da entrega)

As demais colunas da visao sao lidas/derivadas do momento:
  - uf        o estado do cliente (a Liga entrega em SP, MG e RJ)
  - categoria a categoria do item de maior valor do pedido (empate: menor id_produto)
  - cliente_id  o id da pessoa do pedido
  - valor_total e dt_pedido  do proprio pedido

Entrega a lista de pedidos achatados com as colunas (na ordem de COLUNAS):

    id_pedido, dt_pedido, uf, categoria, cliente_id, valor_total, status
"""
from __future__ import annotations

import csv
import os
import random
from collections import defaultdict

# recorte dos primeiros N pedidos do momento (o numero citado na trilha e nos chamados)
N_PEDIDOS = 20000

# A Liga entrega em tres estados; o status (estado da entrega) nao existe no
# universo e e sorteado aqui, com os mesmos pesos de sempre.
STATUS = [("entregue", 82), ("em_transito", 12), ("cancelado", 6)]

# semente propria: derivada da semente do universo (42) e do nome da disciplina
_NOME = "cloud"
SEMENTE_EXTENSAO = 42 * 1000 + sum(ord(c) for c in _NOME)   # 42535

COLUNAS = ["id_pedido", "dt_pedido", "uf", "categoria", "cliente_id", "valor_total", "status"]


def _ler_csv(caminho):
    with open(caminho, encoding="utf-8", newline="") as fh:
        linhas = list(csv.reader(fh))
    # os CSV do momento saem no formato COPY (sem cabecalho): a 1a linha ja e dado
    if linhas and not linhas[0][0].isdigit():
        linhas = linhas[1:]
    return linhas


def estender(momento_dir, n=N_PEDIDOS):
    """Le o momento e devolve a lista de pedidos achatados (ids 1..n)."""
    uni = os.path.join(momento_dir, "universo")
    peds = [r for r in _ler_csv(os.path.join(uni, "pedidos.csv")) if int(r[0]) <= n]
    uf_por_pessoa = {int(r[0]): r[7] for r in _ler_csv(os.path.join(uni, "pessoas.csv"))}

    itens_por_pedido = defaultdict(list)
    for r in _ler_csv(os.path.join(uni, "itens_pedidos.csv")):
        pid = int(r[0])
        if pid <= n:
            # (valor_total, id_produto, categoria)
            itens_por_pedido[pid].append((float(r[6]), int(r[1]), r[3]))

    def categoria_dominante(pid):
        its = itens_por_pedido.get(pid)
        if not its:
            return "outros"
        melhor = max(its, key=lambda t: (t[0], -t[1]))
        return melhor[2]

    rng = random.Random(SEMENTE_EXTENSAO)
    valores = [s for s, _ in STATUS]
    pesos = [w for _, w in STATUS]

    linhas = []
    for r in sorted(peds, key=lambda x: int(x[0])):
        id_pedido = int(r[0])
        id_pessoa = int(r[1])
        dt_pedido = r[2][:10]
        valor_total = round(float(r[3]), 2)
        status = rng.choices(valores, weights=pesos, k=1)[0]
        linhas.append({
            "id_pedido": id_pedido,
            "dt_pedido": dt_pedido,
            "uf": uf_por_pessoa.get(id_pessoa, ""),
            "categoria": categoria_dominante(id_pedido),
            "cliente_id": id_pessoa,
            "valor_total": valor_total,
            "status": status,
        })
    return linhas
