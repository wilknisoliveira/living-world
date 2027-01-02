#!/bin/sh
# Executar no setup do ambiente, a partir de uma revisão aprovada.
set -eu
raiz=$(CDPATH='' cd -P -- "$(dirname -- "$0")/.." && pwd -P)
destino=$(dirname -- "$raiz")/AGENTS.md
origem=$raiz/.codex/workspace.md
if [ ! -s "$origem" ] || [ ! -f "$origem" ] || [ -L "$origem" ] || [ -L "$raiz/.codex" ]; then
    echo "Origem ausente ou inválida: $origem" >&2
    exit 1
fi
if [ -L "$destino" ] && [ "$(readlink -- "$destino")" = "$origem" ]; then
    exit 0
fi
# -T impede que um diretório preexistente receba um link em seu interior.
ln -sT -- "$origem" "$destino"
