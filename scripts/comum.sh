#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh, conferir.sh e cenario.sh.
# Tudo aqui so LE o ambiente: nenhum container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
PORTA_MINIO="${PORTA_MINIO:-9121}"
PORTA_MINIO_CONSOLE="${PORTA_MINIO_CONSOLE:-9122}"
SERVICOS="minio lab"
container() { echo "cloud_$1"; }
saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}
no_lab() { docker compose exec -T lab "$@"; }
exigir_no_ar() {
  local s criados=0 fora=""
  if ! docker info >/dev/null 2>&1; then
    echo; echo -e "  ${R}\xe2\x9d\x8c${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; return 1
  fi
  for s in $SERVICOS; do [ "$(saude "$s")" != ausente ] && criados=$((criados + 1)); done
  if [ "$criados" = 0 ]; then
    echo; echo -e "  ${R}\xe2\x9d\x8c${F} Nenhum servico no ar. Suba o ambiente com ${N}make subir${F}."; echo; return 1
  fi
  for s in $SERVICOS; do case "$(saude "$s")" in healthy|starting) ;; *) fora="$fora $s" ;; esac; done
  if [ -n "$fora" ]; then
    echo; echo -e "  ${R}\xe2\x9d\x8c${F} Fora do ar:$fora. Rode ${N}make subir${F} (estado: make status)"; echo; return 1
  fi
  bash scripts/esperar.sh || return 1
}
