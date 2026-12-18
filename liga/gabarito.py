# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA pronta de uma etapa (para destravar ou para testar a trilha).

    make gabarito e=3     a etapa 3
    make gabarito         todas (do zero)

O gabarito da trilha fica no repositório (pasta gabarito/), como no piloto.
As respostas dos CHAMADOS, não: essas ficam num lugar privado.
"""
import csv
import os
import shutil
import sys

from liga.comum import C, F, V, GABARITO, TRABALHO
from liga.etapas import ETAPAS
from liga import lake, seguranca
from liga.conferir import _cenarios, _precos, custo_referencia


def _copiar(nome):
    os.makedirs(TRABALHO, exist_ok=True)
    shutil.copyfile(os.path.join(GABARITO, nome), os.path.join(TRABALHO, nome))


def aplicar(n):
    n = int(n)
    if n == 1:
        lake.carregar()
        _copiar("01_consulta.sql")
        _copiar("01_sua_vez.md")
    elif n == 2:
        _copiar("02_tempo.csv")
    elif n == 3:
        _copiar("03_equivalencia.csv")
        _copiar("03_sua_vez.md")
    elif n == 4:
        precos, cenarios = _precos(), _cenarios()
        os.makedirs(TRABALHO, exist_ok=True)
        with open(os.path.join(TRABALHO, "04_estimativa.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["cenario", "custo_mensal_usd"])
            for c in cenarios:
                w.writerow([c["cenario"].strip(), "%.2f" % custo_referencia(c, precos)])
    elif n == 5:
        lake.carregar()
        _copiar("05_politica.json")
        seguranca.criar(os.path.join(TRABALHO, "05_politica.json"))
    elif n == 6:
        _copiar("06_adr.md")
    print("%s✅ gabarito da etapa %d aplicado em trabalho/%s" % (V, n, F))
    return 0


def main():
    args = sys.argv[1:]
    if args and args[0].isdigit():
        return aplicar(args[0])
    for n, _, _ in ETAPAS:
        aplicar(n)
    print("%sgabarito completo aplicado.%s" % (C, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
