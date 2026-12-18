# -*- coding: utf-8 -*-
"""
O gerador dos dados da disciplina de Fundamentos de cloud.

A partir da familia 2027.1, os dados NAO sao mais inventados aqui: eles vem do
MOMENTO da Liga Sudoers (universo v1, semente 42), o MESMO universo de todas as
disciplinas. Este curso usa o momento de volume `v1-crescimento-2026-12` (a
loja que cresceu) e um RECORTE dos primeiros 20.000 pedidos.

  - o MOMENTO chega pela imagem SO de dados ghcr.io/sudoers-ai/liga-dados, que o
    docker compose entrega no volume /momento (so leitura).
  - extensao_cloud.py le o momento e monta a VISAO ACHATADA do data lake (uma
    linha por pedido). So a coluna "status" e sorteada (nao existe no universo),
    com semente propria. Nao altera nenhuma linha do momento.

Os dados saem IGUAIS em qualquer maquina (semente fixa), para a conferencia ser
a mesma para todos.

    python -m gerador.gerar_dados            escreve dados/pedidos.csv
    python gerador/gerar_dados.py --saida X  escreve em X/pedidos.csv
"""
import argparse
import csv
import hashlib
import json
import os
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
if _AQUI not in sys.path:
    sys.path.insert(0, _AQUI)

from extensao_cloud import estender, COLUNAS, N_PEDIDOS      # noqa: E402

MOMENTO = os.getenv("MOMENTO", "v1-crescimento-2026-12")
MOMENTO_BASE = os.getenv("MOMENTO_DIR", os.path.join("/momento", MOMENTO))

RAIZ = os.path.dirname(_AQUI)
DESTINO = os.path.join(RAIZ, "dados")


def gerar(momento_dir=MOMENTO_BASE):
    return estender(momento_dir)


def _escrever_csv(linhas, caminho):
    with open(caminho, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLUNAS)
        for l in linhas:
            w.writerow([l[c] for c in COLUNAS])


def resumo(linhas):
    corpo = "\n".join(",".join(str(l[c]) for c in COLUNAS) for l in linhas)
    return {
        "linhas": len(linhas),
        "clientes": len({l["cliente_id"] for l in linhas}),
        "soma_valor_total": round(sum(l["valor_total"] for l in linhas), 2),
        "entregues": sum(1 for l in linhas if l["status"] == "entregue"),
        "sha256_csv": hashlib.sha256(corpo.encode("utf-8")).hexdigest(),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default=DESTINO)
    ap.add_argument("--momento", default=MOMENTO_BASE)
    args = ap.parse_args()
    os.makedirs(args.saida, exist_ok=True)

    if not os.path.isdir(os.path.join(args.momento, "universo")):
        print("  X nao achei o momento em %s (o volume /momento foi entregue?)" % args.momento)
        return 1

    linhas = gerar(args.momento)
    _escrever_csv(linhas, os.path.join(args.saida, "pedidos.csv"))
    with open(os.path.join(args.saida, "MOMENTO.json"), "w", encoding="utf-8") as fh:
        json.dump({"momento": MOMENTO}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    r = resumo(linhas)
    print("  escrito: dados/pedidos.csv  (momento %s: %d pedidos, %d clientes, %d entregues)"
          % (MOMENTO, r["linhas"], r["clientes"], r["entregues"]))
    print("  soma valor_total: %.2f   sha256(csv): %s" % (r["soma_valor_total"], r["sha256_csv"][:16]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
