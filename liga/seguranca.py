# -*- coding: utf-8 -*-
"""
Menor privilegio: cria uma CHAVE DE LEITURA a partir da politica que o aluno
escreveu, e guarda as credenciais em trabalho/05_chave.json.

    make chave f=trabalho/05_politica.json

A politica e uma politica de acesso no padrao da AWS/MinIO (Version, Statement).
Se ela conceder escrita, a prova da etapa 5 vai reprovar: a chave de leitura
NAO pode escrever.
"""
import json
import os
import sys

from liga.comum import C, F, N, R, V, TRABALHO, mc

ACESSO = "chave-leitura"
SEGREDO = "chave-leitura-senha-123"


def criar(politica_path):
    if not os.path.isfile(politica_path):
        print("%s❌ não achei a política: %s%s" % (R, politica_path, F))
        print("   escreva-a primeiro (veja o roteiro da etapa 5) e rode: make chave f=%s" % politica_path)
        return 1
    try:
        json.loads(open(politica_path, encoding="utf-8").read())
    except ValueError as e:
        print("%s❌ a política não é um JSON válido: %s%s" % (R, e, F))
        return 1

    # recria do zero (idempotente)
    mc("admin", "user", "svcacct", "rm", "local", ACESSO, checar=False)
    mc("admin", "user", "svcacct", "add", "local", "cloud-admin",
       "--access-key", ACESSO, "--secret-key", SEGREDO, "--policy", politica_path)

    os.makedirs(TRABALHO, exist_ok=True)
    destino = os.path.join(TRABALHO, "05_chave.json")
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump({"access_key": ACESSO, "secret_key": SEGREDO}, fh, indent=2)
        fh.write("\n")
    print("%s✅ chave de leitura criada%s a partir de %s" % (V, F, politica_path))
    print("   credenciais em trabalho/05_chave.json")
    print("   %sconfira: make conferir e=5%s" % (C, F))
    return 0


def main(args):
    # aceita "criar <politica>" ou so "<politica>"
    if args and args[0] == "criar":
        args = args[1:]
    return criar(args[0] if args else "")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
