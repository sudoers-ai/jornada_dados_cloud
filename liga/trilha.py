# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status           -> make status
    python -m liga.trilha conferir N est    -> make conferir e=N   (N de 0 a 6)

Os dois olham o ESTADO do ambiente (os objetos no storage e os arquivos em
trabalho/), e nunca mexem no seu trabalho.
"""
import os
import sys

from liga.comum import A, C, F, N, R, V, BUCKET, DADOS, OBJETO_BRONZE, TRABALHO, boto, objeto_existe
from liga.conferir import examinar
from liga.etapas import CURTO, ETAPAS, TITULO, ULTIMA, roteiro

SERVICOS = ("minio", "lab")
DESAFIOS = "desafios/desafios.md"


def _minio_responde():
    try:
        boto().list_buckets()
        return True
    except Exception:                                # noqa: BLE001
        return False


# -------------------------------------------------------------- etapa 0
def etapa0(estados):
    from liga.conferir import Relatorio
    rel = Relatorio()
    if estados:
        if all(estados.get(s) == "healthy" for s in SERVICOS):
            rel.ok("os 2 serviços estão prontos (healthy): %s" % ", ".join(SERVICOS))
        for s in SERVICOS:
            e = estados.get(s, "ausente")
            if e == "healthy":
                continue
            if e == "starting":
                rel.erro("serviço %s ainda está iniciando: espere alguns segundos e confira de novo" % s)
            elif e == "ausente":
                rel.erro("serviço %s não foi criado (passo 4 do README: make subir)" % s)
            else:
                rel.erro("serviço %s está parado (%s): make subir (motivo: make logs s=%s)" % (s, e, s))
    if _minio_responde():
        rel.ok("o object storage (MinIO) responde e o bucket pode ser criado")
        if objeto_existe(OBJETO_BRONZE):
            rel.ok("o data lake já tem dados (s3://%s/%s)" % (BUCKET, OBJETO_BRONZE))
        else:
            rel.aviso("o data lake ainda está vazio: você sobe os dados na etapa 1 (make lake-carregar)")
    elif not estados or estados.get("minio") == "healthy":
        rel.erro("o MinIO não respondeu (make logs s=minio; se precisar, make consertar)")
    if os.path.isfile(os.path.join(DADOS, "pedidos.parquet")):
        rel.ok("os dados da Liga estão gerados (dados/pedidos.parquet)")
    else:
        rel.erro("faltam os dados gerados (dados/pedidos.parquet): make carregar")
    if os.path.isdir(TRABALHO):
        rel.ok("a pasta trabalho/ existe (é onde as suas respostas ficam)")
    else:
        rel.aviso("a pasta trabalho/ será criada no make subir")
    return rel


# -------------------------------------------------------------- conferir
def cmd_conferir(n, estados):
    print()
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, TITULO[n], F, roteiro(n)))
    print()
    rel = etapa0(estados) if n == 0 else examinar(n)
    print("\n".join(rel.linhas))
    print()
    seguinte = roteiro(n + 1) if n < ULTIMA else DESAFIOS
    if rel.pend:
        print("%s%d %s a corrigir.%s O texto de cada ❌ diz como resolver. Roteiro: %s"
              % (R, len(rel.pend), "item" if len(rel.pend) == 1 else "itens", F, roteiro(n)))
        print()
        return 1
    print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


# -------------------------------------------------------------- status
def marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


def cmd_status():
    if not _minio_responde():
        print()
        print("  %s%s o object storage não respondeu.%s Suba o ambiente: make subir" % (R, "❌", F))
        print()
        return 0
    print()
    feita, proxima = {}, None
    for n, _, titulo in ETAPAS:
        rel = examinar(n)
        feita[n] = not rel.pend
        if feita[n]:
            estado = "%s✅ conferida%s" % (V, F)
        elif rel.pend:
            estado = "%s⬜ %s%s" % (C, rel.pend[0][:46], F)
        print("  %s%d %-16s%s  %s" % (N, n, CURTO[n], F, estado))
    print()
    proxima = next((n for n, _, _ in ETAPAS if not feita[n]), None)
    if proxima is None:
        print("  %s🏁 Trilha concluída.%s Agora os chamados do dia a dia: make cenarios" % (V, F))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, TITULO[proxima], F))
        print("     roteiro:  %s" % roteiro(proxima))
    print("  %sO detalhe de uma etapa, item por item: make conferir e=%d   (de 0 a %d)%s"
          % (C, proxima if proxima is not None else ULTIMA, ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= ULTIMA:
        estados = dict(par.split("=", 1) for par in args[2].split(",")) if len(args) > 2 and args[2] else {}
        return cmd_conferir(int(args[1]), estados)
    print("uso: python -m liga.trilha status | conferir N [servico=estado,...]   (N de 0 a %d)" % ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
