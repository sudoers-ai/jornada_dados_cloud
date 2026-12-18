#!/usr/bin/env bash
# Junta, num relatorio so, tudo que o instrutor precisa para te ajudar.
set -uo pipefail
linha() { echo; echo "==================== $1 ===================="; }
linha "sistema"
uname -a; docker --version 2>&1; docker compose version 2>&1; make --version 2>&1 | head -1
echo "pasta: $(pwd)"
linha "arquivo .env"
[ -f .env ] && cat .env || echo "(sem .env - usando os padroes)"
linha "containers"
docker ps -a --filter "name=cloud_" --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
linha "buckets e objetos (mc ls)"
docker compose exec -T lab sh -c 'mc alias set local "$S3_ENDPOINT" "$AWS_ACCESS_KEY_ID" "$AWS_SECRET_ACCESS_KEY" >/dev/null 2>&1; mc ls --recursive local/liga-lake 2>&1 | head -30' 2>&1
linha "onde o aluno esta na trilha (make status)"
bash scripts/status.sh 2>&1 | sed 's/\x1b\[[0-9;]*m//g'
for c in cloud_minio cloud_lab; do
  linha "ultimas linhas do log: $c"
  docker logs --tail 15 "$c" 2>&1
done
