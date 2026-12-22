#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Na etapa 4 o aluno so digita o numero: quando erra, a conferencia diz que nao
fechou e nao mostra o valor esperado. Sem laboratorio: o arquivo do aluno e um
duble."""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import conferir                                     # noqa: E402

precos = conferir._precos()
ref = {c["cenario"].strip(): conferir.custo_referencia(c, precos) for c in conferir._cenarios()}
ler_csv = conferir.ler_csv
conferir.tem_trabalho = lambda nome: True


def conferir_com(valores):
    linhas = [{"cenario": c, "custo_mensal_usd": "%.2f" % v} for c, v in valores.items()]
    conferir.ler_csv = lambda caminho: (linhas if caminho.endswith("04_estimativa.csv")
                                        else ler_csv(caminho))
    return conferir.etapa4()


assert not conferir_com(ref).pend, "os valores certos foram reprovados"
errados = {c: v * 2 + 7 for c, v in ref.items()}
rel = conferir_com(errados)
assert len(rel.pend) == len(ref), rel.pend
texto = "\n".join(rel.linhas)
for c, v in ref.items():
    assert "US$ %.2f" % errados[c] in texto, "falta o que o aluno digitou (%s)" % c
    assert "%.2f" % v not in texto, "a mensagem de erro mostra o esperado (%s):\n%s" % (c, texto)
print("OK etapa 4: valor errado reprova sem mostrar o esperado")
