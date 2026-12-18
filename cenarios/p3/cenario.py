# -*- coding: utf-8 -*-
"""p3: migraram o uso para sa-east-1 (Brasil) e a conta de um job batch subiu a toa."""
import csv
import io
import os

import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, PRECOS, boto, objeto_existe
from liga.cenarios import Recusa

PLANO = "custos/plano.csv"
ORCADO = 90.40  # o mesmo volume, em us-east-1
USO = [("armazenamento_gb_mes", 1000), ("egress_gb", 300),
       ("compute_hora", 200), ("requisicoes_1k", 5000)]
REGIAO_RUIM = "sa-east-1"


def _precos():
    tab = {}
    with open(os.path.join(PRECOS, "precos.csv"), encoding="utf-8-sig", newline="") as fh:
        for l in csv.DictReader(fh):
            tab[(l["servico"].strip(), l["regiao"].strip())] = float(l["preco_usd"])
    return tab


def _csv_bytes(regiao):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["servico", "quantidade", "regiao"])
    for s, q in USO:
        w.writerow([s, q, regiao])
    return buf.getvalue().encode("utf-8")


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    boto().put_object(Bucket=BUCKET, Key=PLANO, Body=_csv_bytes(REGIAO_RUIM))


def desfazer():
    try:
        boto().delete_object(Bucket=BUCKET, Key=PLANO)
    except botocore.exceptions.ClientError:
        pass


def conferir(aberto_em):
    precos = _precos()
    try:
        corpo = boto().get_object(Bucket=BUCKET, Key=PLANO)["Body"].read().decode("utf-8")
    except botocore.exceptions.ClientError:
        return [(False, "nao achei o plano em %s: reabra o chamado (make cenario c=p3)" % PLANO)]
    total = 0.0
    regioes = set()
    for l in csv.DictReader(io.StringIO(corpo)):
        serv, reg = l["servico"].strip(), l["regiao"].strip()
        regioes.add(reg)
        if (serv, reg) not in precos:
            return [(False, "regiao desconhecida na linha '%s': use uma regiao da planilha (us-east-1 ou sa-east-1)" % serv)]
        total += float(str(l["quantidade"]).replace(",", ".").strip()) * precos[(serv, reg)]
    total = round(total, 2)
    r = []
    if abs(total - ORCADO) <= max(0.01, ORCADO * 0.01):
        r.append((True, "o plano fecha em US$ %.2f/mes, o mesmo de antes (us-east-1)" % ORCADO))
    else:
        r.append((False, "o plano esta em US$ %.2f/mes (o antigo, em us-east-1, era US$ %.2f): troque a regiao, nao o volume"
                  % (total, ORCADO)))
    if regioes == {"us-east-1"}:
        r.append((True, "o uso voltou todo para us-east-1"))
    else:
        r.append((False, "ainda ha linha fora de us-east-1 (%s): o job e batch, nao precisa da regiao do Brasil" % ", ".join(sorted(regioes))))
    return r
