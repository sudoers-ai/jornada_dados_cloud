#!/usr/bin/env bash
# make conferir e=N - confere UMA etapa da trilha (0 a 6), item por item.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
e="${1:-}"
case "$e" in
  [0-6]) ;;
  *)
    echo "uso: make conferir e=N   (N e a etapa, de 0 a 6)"
    echo "     0 ambiente | 1 storage/compute | 2 formas | 3 provedores | 4 a conta | 5 seguranca | 6 a decisao"
    echo "     Para conferir um chamado: make conferir c=j1"
    exit 1 ;;
esac
exigir_no_ar || exit 1
estados=""
for s in $SERVICOS; do estados="$estados${estados:+,}$s=$(saude "$s")"; done
no_lab python -m liga.trilha conferir "$e" "$estados"
