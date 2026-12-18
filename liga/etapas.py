# -*- coding: utf-8 -*-
"""A trilha, num lugar so: o numero, o apelido e o titulo de cada etapa.

Etapa 0 e o ambiente (nao conta na nota). As etapas 1 a 6 sao as que contam.
"""
ETAPAS = [
    (1, "storage-compute", "Storage e compute separados"),
    (2, "formas-execucao", "Gerenciado, serverless ou cluster"),
    (3, "provedores",      "De um provedor a outro"),
    (4, "a-conta",         "A conta"),
    (5, "seguranca",       "Segurança básica"),
    (6, "a-decisao",       "A decisão"),
]

CURTO = {
    0: "ambiente", 1: "storage/compute", 2: "formas", 3: "provedores",
    4: "a conta", 5: "segurança", 6: "a decisão",
}

TITULO = {0: "Ambiente"}
TITULO.update({n: t for n, _, t in ETAPAS})
PASTA = {n: "trilha/%02d_%s" % (n, slug) for n, slug, _ in ETAPAS}
ULTIMA = max(TITULO)


def roteiro(n):
    return "README.md" if n == 0 else PASTA[n] + "/README.md"
