# -*- coding: utf-8 -*-
"""
O data lake da Liga no object storage.

    python -m liga.lake carregar     sobe dados/pedidos.parquet para s3://liga-lake/bronze/
    python -m liga.lake ler duckdb   le o objeto com o motor DuckDB
    python -m liga.lake ler pyarrow  le o MESMO objeto com o motor pyarrow
"""
import os
import sys

from liga.comum import (A, C, F, N, R, V, BUCKET, DADOS, OBJETO_BRONZE,
                        boto, duck, milhar, pyarrow_fs, host_porta)


def carregar():
    parquet = os.path.join(DADOS, "pedidos.parquet")
    if not os.path.isfile(parquet):
        print("%s❌ dados/pedidos.parquet não existe. Rode: make carregar%s" % (R, F))
        return 1
    with open(parquet, "rb") as fh:
        boto().put_object(Bucket=BUCKET, Key=OBJETO_BRONZE, Body=fh.read())
    con = duck()
    n = con.execute("SELECT count(*) FROM read_parquet('s3://%s/%s')" % (BUCKET, OBJETO_BRONZE)).fetchone()[0]
    print("%s✅ data lake carregado:%s s3://%s/%s  (%s pedidos)"
          % (V, F, BUCKET, OBJETO_BRONZE, milhar(n)))
    print("   %so compute (este container) e o storage (o MinIO) são separados:%s" % (C, F))
    print("   %so dado fica no object storage, não aqui dentro.%s" % (C, F))
    return 0


def ler(motor):
    uri = "s3://%s/%s" % (BUCKET, OBJETO_BRONZE)
    if motor == "duckdb":
        con = duck()
        linhas = con.execute(
            "SELECT uf, count(*) pedidos, round(sum(valor_total),2) faturamento "
            "FROM read_parquet('%s') WHERE status='entregue' GROUP BY uf ORDER BY uf" % uri
        ).fetchall()
        print("%sMotor 1 — DuckDB%s (lendo %s)" % (N, F, uri))
    elif motor == "pyarrow":
        import pyarrow.parquet as pq
        import pyarrow.compute as pc
        tabela = pq.read_table("%s/%s" % (BUCKET, OBJETO_BRONZE), filesystem=pyarrow_fs())
        entregue = tabela.filter(pc.equal(tabela["status"], "entregue"))
        import collections
        agg = collections.defaultdict(lambda: [0, 0.0])
        ufs = entregue["uf"].to_pylist()
        vals = entregue["valor_total"].to_pylist()
        for uf, v in zip(ufs, vals):
            agg[uf][0] += 1
            agg[uf][1] += v
        linhas = [(uf, agg[uf][0], round(agg[uf][1], 2)) for uf in sorted(agg)]
        print("%sMotor 2 — pyarrow%s (lendo %s/%s)" % (N, F, BUCKET, OBJETO_BRONZE))
    else:
        print("uso: python -m liga.lake ler duckdb|pyarrow")
        return 2
    print("   UF   pedidos   faturamento")
    for uf, p, fat in linhas:
        print("   %-4s %8s   %12s" % (uf, milhar(p), "R$ %s" % milhar(round(fat))))
    return 0


def main(args):
    if args[:1] == ["carregar"]:
        return carregar()
    if args[:1] == ["ler"] and len(args) == 2:
        return ler(args[1])
    print("uso: python -m liga.lake carregar | ler duckdb | ler pyarrow")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
