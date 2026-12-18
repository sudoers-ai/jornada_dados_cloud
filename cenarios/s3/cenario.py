# -*- coding: utf-8 -*-
"""s3: provar que da para reerguer o lake em outra regiao, com o dado identico."""
import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, boto, duck, milhar, objeto_existe
from liga.cenarios import Recusa

DR = "liga-lake-dr"  # o bucket que faz as vezes da "outra regiao"


def _apagar_dr():
    cli = boto()
    try:
        for pg in cli.get_paginator("list_objects_v2").paginate(Bucket=DR):
            for o in pg.get("Contents", []):
                cli.delete_object(Bucket=DR, Key=o["Key"])
        cli.delete_bucket(Bucket=DR)
    except botocore.exceptions.ClientError:
        pass


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    _apagar_dr()  # ponto de partida: ainda nao ha copia na outra regiao


def desfazer():
    _apagar_dr()


def conferir(aberto_em):
    cli = boto()
    try:
        cli.head_bucket(Bucket=DR)
    except botocore.exceptions.ClientError:
        return [(False, "ainda nao existe a copia na outra regiao (o bucket %s): replique o lake para la" % DR)]
    r = []
    try:
        n = duck().execute("SELECT count(*) FROM read_parquet('s3://%s/%s')" % (DR, OBJETO_BRONZE)).fetchone()[0]
    except Exception:                                # noqa: BLE001
        return [(False, "o bucket %s existe mas nao tem %s legivel: copie o parquet inteiro" % (DR, OBJETO_BRONZE))]
    r.append((n == 20000, "a copia tem os %s pedidos" % milhar(n) if n == 20000
              else "a copia tem %s linhas (esperado 20.000): copia incompleta" % milhar(n)))
    orig = cli.head_object(Bucket=BUCKET, Key=OBJETO_BRONZE)["ContentLength"]
    try:
        copia = cli.head_object(Bucket=DR, Key=OBJETO_BRONZE)["ContentLength"]
    except botocore.exceptions.ClientError:
        copia = -1
    r.append((copia == orig, "a copia e identica a origem (%s bytes)" % milhar(orig) if copia == orig
              else "a copia nao bate byte a byte com a origem (origem %s, copia %s)" % (milhar(orig), copia)))
    tem = objeto_existe(OBJETO_BRONZE)
    r.append((tem, "o lake original continua no ar" if tem else "o lake original sumiu: copie, nao mova"))
    return r
