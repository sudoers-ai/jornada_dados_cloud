# -*- coding: utf-8 -*-
"""j1: uma chave de 'leitura' com acesso total apagou um relatório do lake."""
import json
import os

import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, RAIZ, TRABALHO, boto, objeto_existe, mc
from liga.cenarios import Recusa
from liga.seguranca import ACESSO, SEGREDO

OBJ = "relatorios/fechamento.csv"
LIXEIRA = ".lixeira/fechamento.csv"
POL = os.path.join(RAIZ, "chamados", "j1_politica.json")
POL_ETAPA5 = os.path.join(TRABALHO, "05_politica.json")
CONTEUDO = b"mes,uf,faturamento\n2026-11,SP,984512.30\n2026-11,MG,412003.11\n2026-11,RJ,233891.044\n"
POL_RUIM = {"Version": "2012-10-17",
            "Statement": [{"Effect": "Allow", "Action": ["s3:*"],
                           "Resource": ["arn:aws:s3:::%s" % BUCKET, "arn:aws:s3:::%s/*" % BUCKET]}]}


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake está vazio: rode make lake-carregar antes de abrir este chamado")
    cli = boto()
    cli.put_object(Bucket=BUCKET, Key=OBJ, Body=CONTEUDO)
    cli.put_object(Bucket=BUCKET, Key=LIXEIRA, Body=CONTEUDO)   # cópia de recuperação
    # a chave que a analista usa foi criada com acesso TOTAL (o defeito):
    # a política ruim fica em chamados/j1_politica.json, que o aluno abre e corrige
    os.makedirs(os.path.dirname(POL), exist_ok=True)
    with open(POL, "w", encoding="utf-8") as fh:
        json.dump(POL_RUIM, fh, indent=2)
        fh.write("\n")
    mc("admin", "user", "svcacct", "rm", "local", ACESSO, checar=False)
    mc("admin", "user", "svcacct", "add", "local", "cloud-admin",
       "--access-key", ACESSO, "--secret-key", SEGREDO, "--policy", POL)
    # o 'acidente': quem só devia ler apagou o relatório
    cli.delete_object(Bucket=BUCKET, Key=OBJ)


def desfazer():
    cli = boto()
    for k in (OBJ, LIXEIRA):
        try:
            cli.delete_object(Bucket=BUCKET, Key=k)
        except botocore.exceptions.ClientError:
            pass
    mc("admin", "user", "svcacct", "rm", "local", ACESSO, checar=False)
    # a chave tem o mesmo nome da que o aluno criou na etapa 5: devolve a dele
    if os.path.isfile(POL_ETAPA5):
        mc("admin", "user", "svcacct", "add", "local", "cloud-admin",
           "--access-key", ACESSO, "--secret-key", SEGREDO, "--policy", POL_ETAPA5, checar=False)
    try:
        os.remove(POL)
    except OSError:
        pass


def conferir(aberto_em):
    r = []
    r.append((objeto_existe(OBJ),
              "o relatório %s está de volta no lake" % OBJ if objeto_existe(OBJ)
              else "o relatório %s ainda está sumido: restaure-o (a cópia está em %s)" % (OBJ, LIXEIRA)))
    # a chave da analista NÃO pode mais escrever/apagar
    try:
        cli = boto(ACESSO, SEGREDO)
    except Exception:                                # noqa: BLE001
        r.append((False, "a chave %s não existe mais: recrie-a só de leitura (make chave f=chamados/j1_politica.json)" % ACESSO))
        return r
    probe = "relatorios/_probe.txt"
    try:
        cli.put_object(Bucket=BUCKET, Key=probe, Body=b"x")
        boto().delete_object(Bucket=BUCKET, Key=probe)
        r.append((False, "a chave %s ainda ESCREVE no lake: deixe-a só de leitura (sem s3:PutObject/DeleteObject)" % ACESSO))
    except botocore.exceptions.ClientError as e:
        if e.response["Error"].get("Code") in ("AccessDenied", "AccessDeniedException"):
            r.append((True, "a chave %s agora só lê: a escrita é negada (AccessDenied)" % ACESSO))
        else:
            r.append((False, "a escrita da chave %s falhou por outro motivo (%s)" % (ACESSO, e.response["Error"].get("Code"))))
    return r
