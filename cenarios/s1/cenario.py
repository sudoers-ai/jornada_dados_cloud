# -*- coding: utf-8 -*-
"""s1: a arquitetura tem um ponto preso num formato proprietario; e se trocar de provedor?"""
import csv
import io

import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, boto, objeto_existe
from liga.cenarios import Recusa

STACK = "arquitetura/stack.csv"
PLANO = "arquitetura/plano_saida.md"

# o lock-in: o data warehouse guarda a tabela num formato interno proprietario
STACK_RUIM = [
    ("object storage", "Amazon S3", "Parquet"),
    ("data warehouse", "Amazon Redshift", "formato interno do Redshift (proprietario)"),
    ("processamento", "Amazon EMR (Spark)", "Parquet"),
]
ABERTOS = ("iceberg", "delta", "hudi", "parquet", "orc")
PROVEDORES = ("aws", "azure")  # mais o Google, checado a parte


def _csv_bytes(linhas):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["componente", "servico", "formato"])
    for c, s, f in linhas:
        w.writerow([c, s, f])
    return buf.getvalue().encode("utf-8")


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    cli = boto()
    cli.put_object(Bucket=BUCKET, Key=STACK, Body=_csv_bytes(STACK_RUIM))
    # o plano de saida ainda nao existe: e o aluno que escreve


def desfazer():
    cli = boto()
    for pg in cli.get_paginator("list_objects_v2").paginate(Bucket=BUCKET, Prefix="arquitetura/"):
        for o in pg.get("Contents", []):
            try:
                cli.delete_object(Bucket=BUCKET, Key=o["Key"])
            except botocore.exceptions.ClientError:
                pass


def conferir(aberto_em):
    cli = boto()
    r = []
    # 1) a stack nao pode mais ter formato proprietario (o lock-in)
    try:
        corpo = cli.get_object(Bucket=BUCKET, Key=STACK)["Body"].read().decode("utf-8")
    except botocore.exceptions.ClientError:
        return [(False, "nao achei a stack em %s: reabra o chamado (make cenario c=s1)" % STACK)]
    linhas = list(csv.DictReader(io.StringIO(corpo)))
    presos = [l["componente"].strip() for l in linhas if "propriet" in (l.get("formato") or "").lower()]
    if presos:
        r.append((False, "ainda ha formato proprietario (lock-in) em: %s" % ", ".join(presos)))
    else:
        r.append((True, "nenhum componente usa formato proprietario"))
    dw = next((l for l in linhas if "warehouse" in (l.get("componente") or "").lower()
               or "tabela" in (l.get("componente") or "").lower()), None)
    if dw is None:
        r.append((False, "a stack precisa ter a linha do data warehouse (a tabela analitica)"))
    elif any(a in (dw.get("formato") or "").lower() for a in ABERTOS):
        r.append((True, "a tabela analitica passou a um formato aberto e portavel (%s)" % dw["formato"].strip()))
    else:
        r.append((False, "a tabela analitica precisa de um formato aberto (Iceberg, Delta, Hudi, Parquet...)"))
    # 2) o plano de saida precisa existir e cobrir os tres provedores + portabilidade
    try:
        plano = cli.get_object(Bucket=BUCKET, Key=PLANO)["Body"].read().decode("utf-8").lower()
    except botocore.exceptions.ClientError:
        r.append((False, "falta o plano de saida em %s: escreva como a Liga migra para outro provedor" % PLANO))
        return r
    if len(plano.strip()) < 200:
        r.append((False, "o plano de saida esta curto demais: explique a migracao componente a componente"))
        return r
    faltam = [p for p in PROVEDORES if p not in plano] + (["google/gcp"] if ("google" not in plano and "gcp" not in plano) else [])
    if faltam:
        r.append((False, "o plano de saida nao cita os tres provedores (falta: %s)" % ", ".join(faltam)))
    elif not any(a in plano for a in ABERTOS):
        r.append((False, "o plano de saida precisa apontar o formato aberto que destrava a troca"))
    elif "portab" not in plano and "portav" not in plano and "portáv" not in plano:
        r.append((False, "o plano de saida precisa argumentar a portabilidade (por que roda nos tres)"))
    else:
        r.append((True, "o plano de saida cobre AWS, Azure e Google Cloud e justifica a portabilidade"))
    return r
