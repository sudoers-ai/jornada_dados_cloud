# -*- coding: utf-8 -*-
"""j3: arquivos de teste poluíram a pasta bronze do lake."""
import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, duck, milhar, objeto_existe, boto

LIXO = ["bronze/tmp/a.tmp", "bronze/tmp/b.tmp", "bronze/debug.log"]


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        from liga.cenarios import Recusa
        raise Recusa("o data lake está vazio: rode make lake-carregar antes de abrir este chamado")
    cli = boto()
    for k in LIXO:
        cli.put_object(Bucket=BUCKET, Key=k, Body=b"lixo de teste, nao deveria estar aqui\n")


def desfazer():
    cli = boto()
    for k in LIXO:
        try:
            cli.delete_object(Bucket=BUCKET, Key=k)
        except botocore.exceptions.ClientError:
            pass


def _sob_bronze():
    cli = boto()
    chaves = []
    paginador = cli.get_paginator("list_objects_v2")
    for pg in paginador.paginate(Bucket=BUCKET, Prefix="bronze/"):
        for o in pg.get("Contents", []):
            chaves.append(o["Key"])
    return chaves


def conferir(aberto_em):
    r = []
    chaves = _sob_bronze()
    sobra = [k for k in chaves if k != OBJETO_BRONZE]
    if sobra:
        r.append((False, "ainda há arquivo de teste em bronze/: %s" % ", ".join(sobra[:4])))
    else:
        r.append((True, "a pasta bronze/ está limpa: só o dado da Liga (%s)" % OBJETO_BRONZE))
    # o dado de verdade tem que continuar inteiro
    if not objeto_existe(OBJETO_BRONZE):
        r.append((False, "você apagou o dado de verdade (%s): limpe só o lixo, não os pedidos" % OBJETO_BRONZE))
        return r
    n = duck().execute("SELECT count(*) FROM read_parquet('s3://%s/%s')" % (BUCKET, OBJETO_BRONZE)).fetchone()[0]
    if n == 20000:
        r.append((True, "os %s pedidos continuam intactos" % milhar(n)))
    else:
        r.append((False, "o arquivo de pedidos foi alterado (%s linhas, esperado 20.000)" % milhar(n)))
    return r
