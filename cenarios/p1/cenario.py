# -*- coding: utf-8 -*-
"""p1: a fatura veio ~3x maior por causa de um egress (saida de dados) disparado."""
import csv
import io
import os

import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, PRECOS, boto, objeto_existe
from liga.cenarios import Recusa

FATURA = "custos/fatura.csv"
REGIAO = "us-east-1"
ORCADO = 70.80
# o uso real do mes; o egress esta inflado (o normal e 100 GB)
USO_RUIM = [("armazenamento_gb_mes", 1000), ("egress_gb", 1700),
            ("compute_hora", 200), ("requisicoes_1k", 1000)]


def _precos():
    tab = {}
    with open(os.path.join(PRECOS, "precos.csv"), encoding="utf-8-sig", newline="") as fh:
        for l in csv.DictReader(fh):
            tab[(l["servico"].strip(), l["regiao"].strip())] = float(l["preco_usd"])
    return tab


def _csv_bytes(linhas):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["servico", "quantidade"])
    for s, q in linhas:
        w.writerow([s, q])
    return buf.getvalue().encode("utf-8")


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    boto().put_object(Bucket=BUCKET, Key=FATURA, Body=_csv_bytes(USO_RUIM))


def desfazer():
    try:
        boto().delete_object(Bucket=BUCKET, Key=FATURA)
    except botocore.exceptions.ClientError:
        pass


def _total():
    precos = _precos()
    corpo = boto().get_object(Bucket=BUCKET, Key=FATURA)["Body"].read().decode("utf-8")
    total = 0.0
    for l in csv.DictReader(io.StringIO(corpo)):
        q = float(str(l["quantidade"]).replace(",", ".").strip())
        total += q * precos[(l["servico"].strip(), REGIAO)]
    return round(total, 2)


def conferir(aberto_em):
    try:
        total = _total()
    except botocore.exceptions.ClientError:
        return [(False, "nao achei a fatura em %s: reabra o chamado (make cenario c=p1)" % FATURA)]
    except KeyError as e:
        return [(False, "a fatura tem um servico que nao esta na planilha de precos (%s)" % e)]
    r = []
    if abs(total - ORCADO) <= max(0.01, ORCADO * 0.01):
        r.append((True, "a fatura fecha com o orcado: US$ %.2f/mes (planilha precos/precos.csv, us-east-1)" % ORCADO))
    else:
        r.append((False, "a fatura ainda esta em US$ %.2f/mes (o orcado e US$ %.2f): ache a linha fora de proporcao"
                  % (total, ORCADO)))
    tem = objeto_existe(OBJETO_BRONZE)
    r.append((tem, "o dado da Liga continua no lake" if tem else "o dado base sumiu: mexa so na fatura, nao nos pedidos"))
    return r
