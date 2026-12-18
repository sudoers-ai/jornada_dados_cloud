# -*- coding: utf-8 -*-
"""
Base das ferramentas da disciplina: cores, caminhos e os acessos ao object
storage (S3/MinIO). Tudo roda DENTRO do container do lab.
"""
import json
import os
import subprocess

# cores do terminal (iguais em toda a Jornada)
V = "\033[92m"; A = "\033[93m"; R = "\033[91m"; C = "\033[90m"; N = "\033[1m"; F = "\033[0m"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
TRABALHO = os.path.join(RAIZ, "trabalho")
GABARITO = os.path.join(RAIZ, "gabarito")
PRECOS = os.path.join(RAIZ, "precos")

BUCKET = "liga-lake"
OBJETO_BRONZE = "bronze/pedidos.parquet"

ENDPOINT = os.getenv("S3_ENDPOINT", "http://minio:9000")
CHAVE = os.getenv("AWS_ACCESS_KEY_ID", "cloud-admin")
SEGREDO = os.getenv("AWS_SECRET_ACCESS_KEY", "cloud-admin-senha")
REGIAO = os.getenv("AWS_DEFAULT_REGION", "us-east-1")


def milhar(n):
    return "{:,}".format(n).replace(",", ".")


def host_porta():
    """O endpoint sem o http://, para o DuckDB (ex.: minio:9000)."""
    return ENDPOINT.split("://", 1)[-1]


def boto(chave=None, segredo=None):
    """Um cliente S3 (boto3) para o MinIO. Sem args, usa o admin."""
    import boto3
    from botocore.config import Config
    return boto3.client(
        "s3",
        endpoint_url=ENDPOINT,
        aws_access_key_id=chave or CHAVE,
        aws_secret_access_key=segredo or SEGREDO,
        region_name=REGIAO,
        config=Config(signature_version="s3v4", s3={"addressing_style": "path"},
                      retries={"max_attempts": 1}),
    )


def duck():
    """Uma conexao DuckDB ja apontada para o object storage da Liga."""
    import duckdb
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute("SET s3_endpoint=?", [host_porta()])
    con.execute("SET s3_access_key_id=?", [CHAVE])
    con.execute("SET s3_secret_access_key=?", [SEGREDO])
    con.execute("SET s3_url_style='path'")
    con.execute("SET s3_use_ssl=false")
    con.execute("SET s3_region=?", [REGIAO])
    return con


def pyarrow_fs():
    """Um sistema de arquivos S3 do pyarrow (o 'segundo motor')."""
    import pyarrow.fs as fs
    return fs.S3FileSystem(
        access_key=CHAVE, secret_key=SEGREDO,
        endpoint_override=host_porta(), scheme="http", region=REGIAO,
    )


def mc(*args, checar=True):
    """Roda o cliente mc com o alias 'local' ja configurado."""
    cfg = os.getenv("MC_CONFIG_DIR", "/tmp/mc")
    os.makedirs(cfg, exist_ok=True)
    base = ["mc", "--config-dir", cfg]
    subprocess.run(base + ["alias", "set", "local", ENDPOINT, CHAVE, SEGREDO],
                   capture_output=True, text=True)
    r = subprocess.run(base + list(args), capture_output=True, text=True)
    if checar and r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip())
    return r


def objeto_existe(chave_obj):
    import botocore
    try:
        boto().head_object(Bucket=BUCKET, Key=chave_obj)
        return True
    except botocore.exceptions.ClientError:
        return False


def ler_trabalho(nome):
    with open(os.path.join(TRABALHO, nome), encoding="utf-8") as fh:
        return fh.read()
