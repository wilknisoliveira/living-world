#!/bin/sh
# Teste offline do bloco de instalação publicado no fluxo.
set -eu
raiz=$(pwd -P)
temp=$(mktemp -d "$raiz/.teste-cloud.XXXXXXXX")
trap 'rm -rf -- "$temp"' EXIT
export GIT_AUTHOR_NAME=Teste GIT_AUTHOR_EMAIL=teste@example.invalid
export GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
git init -q -b main "$temp/origem"
cd "$temp/origem"
git commit -q --allow-empty -m base
git switch -qc dev
mkdir scripts .codex
cp "$raiz"/scripts/setup-cloud.sh "$raiz"/scripts/vincular-workspace.sh scripts/
cp "$raiz"/.codex/workspace.md .codex/
git add scripts .codex
git commit -qm setup
alvo=$(git rev-parse HEAD)
sed -n '/^  cd \/workspace\/living-world$/,/^  sh -c /p' "$raiz/docs/fluxo-de-trabalho.md" |
    sed '1d' > "$temp/instalar"
test -s "$temp/instalar"
instalar() { sh -e "$temp/instalar"; }
recusar() {
    antes=$(git rev-parse HEAD)
    if instalar; then echo "Aceitou estado inseguro" >&2; exit 1; fi
    test "$(git rev-parse HEAD)" = "$antes"
}
for caso in nova atrasada ocupado alterada divergente; do
    mkdir "$temp/$caso"
    git clone -qb main "$temp/origem" "$temp/$caso/living-world"
    cd "$temp/$caso/living-world"
    case "$caso" in
        atrasada) git branch work ;;
        ocupado)
            echo preservar > ../AGENTS.md
            recusar
            test "$(cat ../AGENTS.md)" = preservar
            continue ;;
        alterada)
            echo preservar > local
            recusar
            test "$(cat local)" = preservar
            continue ;;
        divergente)
            git switch -qc work
            git commit --allow-empty -qm exclusivo
            recusar
            continue ;;
    esac
    instalar
    instalar
    test "$(git branch --show-current)" = work
    test "$(git rev-parse HEAD)" = "$alvo"
    test "$(readlink -e ../AGENTS.md)" = "$PWD/.codex/workspace.md"
    test -z "$(git status --porcelain)"
done
echo 'OK: criação, fast-forward, repetição e recusas do setup.'
