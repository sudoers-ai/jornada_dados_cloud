#!/usr/bin/env bash
# make limpar - APAGA os containers e os volumes DESTE projeto e so deles.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
if [ -z "$projeto" ]; then
  echo -e "  ${R}❌${F} nao consegui ler o docker-compose.yml. O Docker esta aberto? (make verificar)"; exit 1
fi
containers=$(docker ps -a --filter "label=com.docker.compose.project=$projeto" --format '{{.Names}}' 2>/dev/null | sort)
echo
if [ -z "$containers" ]; then echo "  Nada para apagar: o ambiente deste repositorio nao existe."; echo; exit 0; fi
echo -e "${N}Vai ser APAGADO (sem volta):${F}"
for c in $containers; do printf "  container  %s\n" "$c"; done
echo "  volume     o object storage (o bucket liga-lake e tudo que esta nele)"
echo
echo "  O seu trabalho em trabalho/ continua na pasta."
echo "  So quer encerrar? Use make derruba: ele mantem os dados."
echo
if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  if [ "$resposta" != "APAGAR" ]; then echo "  Nada foi apagado."; echo; exit 0; fi
fi
if ! docker compose down -v; then
  echo; echo -e "  ${R}❌${F} o Docker nao conseguiu apagar tudo: leia a mensagem acima e rode de novo."; echo; exit 1
fi
echo; echo -e "  ${V}✅${F} ambiente apagado. Para recomecar: make subir"; echo
