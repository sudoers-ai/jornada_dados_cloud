# -*- coding: utf-8 -*-
"""
Testa a trilha do jeito que o instrutor conferiria: do ZERO, aplicando o
gabarito e conferindo todas as etapas.

    make testar-trilha

Limpa o object storage, a pasta trabalho/ e a chave de leitura; aplica o
gabarito de todas as etapas; e confere as 6. Falha se alguma não fechar.
"""
import os
import shutil
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import A, C, F, R, V, BUCKET, TRABALHO, boto, mc      # noqa: E402
from liga import gabarito                                            # noqa: E402
from liga.conferir import conferiu                                   # noqa: E402
from liga.etapas import ETAPAS                                       # noqa: E402
from liga.seguranca import ACESSO                                    # noqa: E402


def limpar():
    print("Limpando o object storage, trabalho/ e a chave de leitura...")
    cli = boto()
    pag = cli.get_paginator("list_objects_v2")
    for pg in pag.paginate(Bucket=BUCKET):
        for o in pg.get("Contents", []):
            cli.delete_object(Bucket=BUCKET, Key=o["Key"])
    mc("admin", "user", "svcacct", "rm", "local", ACESSO, checar=False)
    mc("anonymous", "set", "none", "local/%s" % BUCKET, checar=False)
    if os.path.isdir(TRABALHO):
        shutil.rmtree(TRABALHO)


def main():
    limpar()
    print("Aplicando o gabarito de todas as etapas...")
    for n, _, _ in ETAPAS:
        gabarito.aplicar(n)
    print()
    ok = conferiu("todas", silencioso=False)
    print(("%s✅ Trilha aplicada e todas as 6 etapas conferidas.%s" if ok
           else "%s❌ Alguma etapa não conferiu.%s") % (V if ok else R, F))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
