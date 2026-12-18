# -*- coding: utf-8 -*-
"""j2: o bucket do lake foi deixado público (acesso anônimo de leitura)."""
import botocore

from liga.comum import BUCKET, ENDPOINT, OBJETO_BRONZE, objeto_existe, mc


def _anonimo():
    """Um cliente S3 SEM credenciais, para testar o acesso público."""
    import boto3
    from botocore import UNSIGNED
    from botocore.config import Config
    return boto3.client("s3", endpoint_url=ENDPOINT,
                        config=Config(signature_version=UNSIGNED, s3={"addressing_style": "path"},
                                      retries={"max_attempts": 1}))


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        from liga.cenarios import Recusa
        raise Recusa("o data lake está vazio: rode make lake-carregar antes de abrir este chamado")
    # o defeito: alguém abriu o bucket para a internet
    mc("anonymous", "set", "download", "local/%s" % BUCKET)


def desfazer():
    mc("anonymous", "set", "none", "local/%s" % BUCKET, checar=False)


def conferir(aberto_em):
    r = []
    publico = True
    try:
        _anonimo().get_object(Bucket=BUCKET, Key=OBJETO_BRONZE)
    except botocore.exceptions.ClientError:
        publico = False
    if publico:
        r.append((False, "o bucket %s ainda está PÚBLICO: qualquer um lê o lake sem credencial" % BUCKET))
    else:
        r.append((True, "o acesso anônimo ao bucket %s foi fechado (sem credencial, não lê)" % BUCKET))
    # o dado continua lá para quem tem credencial
    r.append((objeto_existe(OBJETO_BRONZE),
              "o dado continua no lake para quem tem credencial" if objeto_existe(OBJETO_BRONZE)
              else "o dado sumiu: feche o acesso público SEM apagar o lake"))
    return r
