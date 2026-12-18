# -*- coding: utf-8 -*-
"""
O MESMO job, em tres formas de execucao (containers locais que simulam a nuvem).

    make forma-gerenciado    roda no lab que ja está ligado (um serviço sempre de pé)
    make forma-serverless    sobe um container só para o job e o descarta (docker compose run --rm)
    make forma-cluster       sobe várias cópias efêmeras (um cluster sob demanda)

O job em si e simples: ler o lake e somar o faturamento. O que muda e o
CICLO DE VIDA do compute — e é dele que sai a conta. A tabela de tempo
ocioso x tempo de uso você monta na etapa 2 (trabalho/02_tempo.csv).
"""
import os
import socket
import sys

from liga.comum import C, F, N, V, BUCKET, OBJETO_BRONZE, duck, milhar

HISTORIA = {
    "gerenciado": "serviço gerenciado SEMPRE LIGADO: responde na hora, e você paga as 24 h, use ou não",
    "serverless": "função SOB DEMANDA: liga só para o job e desliga; você paga só o tempo de uso",
    "cluster":    "cluster SOB DEMANDA: várias máquinas sobem juntas para o job e caem no fim",
}


def rodar(forma):
    if forma not in HISTORIA:
        print("uso: python -m liga.formas gerenciado|serverless|cluster")
        return 2
    con = duck()
    total = con.execute(
        "SELECT round(sum(valor_total),2) FROM read_parquet('s3://%s/%s') WHERE status='entregue'"
        % (BUCKET, OBJETO_BRONZE)
    ).fetchone()[0]
    print()
    print("  %sForma: %s%s" % (N, forma, F))
    print("  %s%s%s" % (C, HISTORIA[forma], F))
    print("  máquina (container): %s" % socket.gethostname())
    print("  %s✅ job concluído:%s faturamento entregue = R$ %s" % (V, F, milhar(round(total or 0))))
    print()
    return 0


if __name__ == "__main__":
    sys.exit(rodar(sys.argv[1] if len(sys.argv) > 1 else ""))
