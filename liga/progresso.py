# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso"""
from liga.comum import C, F, N, V
from liga.conferir import examinar
from liga.etapas import ETAPAS


def progresso():
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    feitas = 0
    for n, _, titulo in ETAPAS:
        ok = not examinar(n).pend
        if ok:
            feitas += 1
        estado = "%s✅ conferida%s" % (V, F) if ok else "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-36s %s" % (n, titulo, estado))
    total = len(ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas com prova concluídas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os chamados: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
