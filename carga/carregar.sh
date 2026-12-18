#!/usr/bin/env bash
# ==========================================================================
# Roda DENTRO do container do lab (o make chama por voce).
# Gera os dados da Liga (sempre iguais), monta o parquet, configura o mc e
# garante o bucket do data lake. Nao sobe nada para o lake: isso e a etapa 1.
# ==========================================================================
set -euo pipefail
cd /app

echo "  gerando os dados da Liga a partir do momento (deterministicos)..."
python -m gerador.gerar_dados

echo "  montando o parquet (dados/pedidos.parquet)..."
python - <<'PY'
import duckdb, os
raiz = "/app/dados"
con = duckdb.connect()
con.execute("""
    COPY (SELECT * FROM read_csv('%s/pedidos.csv', header=true, auto_detect=true) ORDER BY id_pedido)
    TO '%s/pedidos.parquet' (FORMAT parquet, COMPRESSION zstd)
""" % (raiz, raiz))
print("  parquet pronto")
PY

echo "  configurando o cliente mc e o bucket do data lake..."
mc alias set local "${S3_ENDPOINT:-http://minio:9000}" "${AWS_ACCESS_KEY_ID}" "${AWS_SECRET_ACCESS_KEY}" >/dev/null
mc mb --ignore-existing local/liga-lake >/dev/null
mkdir -p /app/trabalho

echo ""
echo "  ✅ Ambiente carregado: dados/pedidos.parquet gerado, bucket liga-lake pronto."
