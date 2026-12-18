# A bancada de cloud do aluno: Python, DuckDB, pyarrow, boto3 e o cliente mc.
# O aluno nao instala nada na maquina.
FROM pgsty/minio:RELEASE.2026-08-04T00-00-00Z AS minio

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    TZ=America/Sao_Paulo \
    HOME=/tmp

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# o cliente mc, da mesma versao do servidor (o fork pgsty o inclui, como mcli).
# E um binario estatico: roda no python:slim sem dependencia.
COPY --from=minio /usr/bin/mcli /usr/local/bin/mc

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

WORKDIR /app
CMD ["sleep", "infinity"]
