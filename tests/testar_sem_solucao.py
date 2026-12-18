# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): confere que, SEM
nenhum trabalho feito (o data lake vazio e a pasta trabalho/ sem respostas),
todas as 6 etapas da trilha REPROVAM. E a garantia de que o repositorio
publico nao traz gabarito vazado.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

So LE o estado do ambiente. Nao imprime numero nem resposta: so o nome da
etapa e reprovado/ok.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import F, R, V                          # noqa: E402
from liga.conferir import conferiu                       # noqa: E402
from liga.etapas import CURTO, ETAPAS                     # noqa: E402


def main():
    vazaram = []
    for n, _, _ in ETAPAS:
        if conferiu(n):
            vazaram.append(n)
            print("  %s❌%s etapa %d (%s) passou SEM trabalho feito" % (R, F, n, CURTO[n]))
        else:
            print("  %s✅%s etapa %d reprova sem trabalho feito" % (V, F, n))
    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram sem trabalho (gabarito vazado?).%s" % (R, len(vazaram), F))
        return 1
    print("%s✅ as %d etapas reprovam sem trabalho.%s" % (V, len(ETAPAS), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
