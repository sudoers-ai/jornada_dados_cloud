# -*- coding: utf-8 -*-
"""p2: a senha do object storage foi gravada em texto puro dentro de um objeto do lake."""
import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, SEGREDO, boto, objeto_existe
from liga.cenarios import Recusa

OBJ = "config/app_prod.env"


def _conteudo():
    return ("# configuracao do app de ingestao\n"
            "S3_ENDPOINT=http://minio:9000\n"
            "AWS_ACCESS_KEY_ID=cloud-admin\n"
            "AWS_SECRET_ACCESS_KEY=%s\n"
            "LOG_LEVEL=info\n") % SEGREDO


def _limpar_config():
    cli = boto()
    for pg in cli.get_paginator("list_objects_v2").paginate(Bucket=BUCKET, Prefix="config/"):
        for o in pg.get("Contents", []):
            try:
                cli.delete_object(Bucket=BUCKET, Key=o["Key"])
            except botocore.exceptions.ClientError:
                pass


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    _limpar_config()  # parte de um estado limpo (idempotente)
    # o defeito: alguem subiu um .env com o segredo em texto puro para o lake
    boto().put_object(Bucket=BUCKET, Key=OBJ, Body=_conteudo().encode("utf-8"))


def desfazer():
    _limpar_config()


def _expostos():
    """Objetos do lake (menos o parquet de dados) cujo conteudo traz o segredo em texto puro."""
    cli = boto()
    achados = []
    for pg in cli.get_paginator("list_objects_v2").paginate(Bucket=BUCKET):
        for o in pg.get("Contents", []):
            k = o["Key"]
            if k == OBJETO_BRONZE:
                continue
            corpo = cli.get_object(Bucket=BUCKET, Key=k)["Body"].read()
            if SEGREDO.encode("utf-8") in corpo:
                achados.append(k)
    return achados


def conferir(aberto_em):
    r = []
    achados = _expostos()
    if achados:
        r.append((False, "o segredo ainda esta em texto puro no lake: %s" % ", ".join(achados[:4])))
    else:
        r.append((True, "nenhum objeto do lake guarda o segredo em texto puro"))
    tem = objeto_existe(OBJETO_BRONZE)
    r.append((tem, "o dado da Liga continua no lake" if tem else "o dado base sumiu: tire so o segredo, nao os pedidos"))
    return r
