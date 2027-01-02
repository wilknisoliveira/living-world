#!/bin/sh
# Executar somente no setup do Living World, na raiz do clone, com o SHA
# de dev obtido pelo Install script. Pode ser lido pelo Git antes do checkout.
set -eu
falhar() { echo "$*" >&2; exit 1; }

[ "$(pwd -P)" = "$(git rev-parse --show-toplevel)" ] || falhar "Execute na raiz do clone."
sha=${1:?Informe o SHA completo de dev}
[ "$(git rev-parse --verify "$sha^{commit}")" = "$sha" ] || falhar "SHA inválido."
remoto=$(git ls-remote --exit-code origin refs/heads/dev)
[ "${remoto%%[[:space:]]*}" = "$sha" ] || falhar "dev mudou. Repita o setup."
estado=$(git --no-optional-locks status --porcelain --untracked-files=all)
[ -z "$estado" ] || falhar "Checkout com alterações. Preserve o trabalho local."
for item in MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD rebase-merge rebase-apply sequencer; do
    [ ! -e "$(git rev-parse --git-path "$item")" ] || falhar "Operação Git em andamento."
done
for arquivo in .codex/workspace.md scripts/vincular-workspace.sh; do
    modo=$(git ls-tree "$sha" -- "$arquivo")
    case "$modo" in
        100644*|100755*) ;;
        *) falhar "Arquivo de setup ausente ou inválido: $arquivo" ;;
    esac
done
link="$(dirname "$(pwd -P)")/AGENTS.md"
if [ -L "$link" ] || [ -e "$link" ]; then
    [ "$(readlink "$link")" = "$PWD/.codex/workspace.md" ] || falhar "Destino ocupado: $link"
fi
if git show-ref --verify --quiet refs/heads/work; then
    git merge-base --is-ancestor refs/heads/work "$sha" || falhar "work possui commits exclusivos."
    git switch --no-overwrite-ignore work
    git merge --ff-only --no-overwrite-ignore "$sha"
else
    git switch --no-overwrite-ignore --no-track -c work "$sha"
fi
[ "$(git rev-parse HEAD)" = "$sha" ] || falhar "Revisão inesperada."
sh scripts/vincular-workspace.sh
test -s "$link"
printf 'work = dev = %s, entrada %s\n' "$sha" "$(readlink -e "$link")"
