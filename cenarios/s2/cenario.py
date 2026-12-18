# -*- coding: utf-8 -*-
"""s2: todo mundo usa a chave de administrador; criar chaves de menor privilegio por papel."""
import botocore

from liga.comum import BUCKET, OBJETO_BRONZE, boto, objeto_existe, mc
from liga.cenarios import Recusa

BI = ("chave-bi", "chave-bi-senha-123")              # so leitura do lake
ING = ("chave-ingestao", "chave-ingestao-senha-123")  # so escreve em bronze/, nao le o confidencial
RH = "rh/folha_novembro.csv"
RH_CONTEUDO = b"colaborador,cargo,salario_brl\nA. Souza,analista,7200\nB. Lima,engenheiro,9100\n"
PROBE = "bronze/_probe_ingestao.txt"


def abrir():
    if not objeto_existe(OBJETO_BRONZE):
        raise Recusa("o data lake esta vazio: rode make lake-carregar antes de abrir este chamado")
    # um dado confidencial que a chave de ingestao NAO pode ler
    boto().put_object(Bucket=BUCKET, Key=RH, Body=RH_CONTEUDO)
    # ponto de partida: nenhuma das duas chaves existe (so o cloud-admin)
    for ak, _ in (BI, ING):
        mc("admin", "user", "svcacct", "rm", "local", ak, checar=False)


def desfazer():
    for ak, _ in (BI, ING):
        mc("admin", "user", "svcacct", "rm", "local", ak, checar=False)
    cli = boto()
    for k in (RH, PROBE):
        try:
            cli.delete_object(Bucket=BUCKET, Key=k)
        except botocore.exceptions.ClientError:
            pass


def _codigo(e):
    return e.response["Error"].get("Code")


def _negado(e):
    return _codigo(e) in ("AccessDenied", "AccessDeniedException")


def conferir(aberto_em):
    r = []
    # ---- chave de BI: le o lake, mas NAO escreve ----
    cli_bi = boto(*BI)
    try:
        cli_bi.get_object(Bucket=BUCKET, Key=OBJETO_BRONZE)
        le_bi = True
    except botocore.exceptions.ClientError as e:
        if _codigo(e) in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            r.append((False, "a chave de BI (%s) nao existe: crie-a so de leitura" % BI[0]))
            le_bi = None
        else:
            le_bi = False
    if le_bi:
        r.append((True, "a chave de BI le o lake (get_object em %s)" % OBJETO_BRONZE))
        try:
            cli_bi.put_object(Bucket=BUCKET, Key="bronze/_probe_bi.txt", Body=b"x")
            r.append((False, "a chave de BI CONSEGUIU ESCREVER: ela devia ser so de leitura"))
            boto().delete_object(Bucket=BUCKET, Key="bronze/_probe_bi.txt")
        except botocore.exceptions.ClientError as e:
            r.append((_negado(e), "a chave de BI nao escreve (negada)" if _negado(e)
                      else "a escrita da chave de BI falhou por outro motivo (%s)" % _codigo(e)))
    elif le_bi is False:
        r.append((False, "a chave de BI nao conseguiu LER o lake: a politica precisa de s3:GetObject em bronze/"))

    # ---- chave de ingestao: escreve em bronze/, mas NAO le o confidencial rh/ ----
    cli_ing = boto(*ING)
    try:
        cli_ing.put_object(Bucket=BUCKET, Key=PROBE, Body=b"ok")
        escreve = True
        boto().delete_object(Bucket=BUCKET, Key=PROBE)
    except botocore.exceptions.ClientError as e:
        if _codigo(e) in ("InvalidAccessKeyId", "SignatureDoesNotMatch"):
            r.append((False, "a chave de ingestao (%s) nao existe: crie-a so com escrita em bronze/" % ING[0]))
            escreve = None
        else:
            escreve = False
    if escreve:
        r.append((True, "a chave de ingestao escreve em bronze/"))
        try:
            cli_ing.get_object(Bucket=BUCKET, Key=RH)
            r.append((False, "a chave de ingestao LEU o confidencial %s: ela devia ficar presa a bronze/" % RH))
        except botocore.exceptions.ClientError as e:
            r.append((_negado(e), "a chave de ingestao nao le o confidencial rh/ (negada)" if _negado(e)
                      else "a leitura do rh/ pela ingestao falhou por outro motivo (%s)" % _codigo(e)))
    elif escreve is False:
        r.append((False, "a chave de ingestao nao conseguiu escrever em bronze/: a politica precisa de s3:PutObject em bronze/"))

    tem = objeto_existe(OBJETO_BRONZE)
    r.append((tem, "o dado da Liga continua no lake" if tem else "o dado base sumiu"))
    return r
