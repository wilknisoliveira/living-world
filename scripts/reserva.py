"""Piloto de reserva cooperativa por issue. Não altera arquivos da entrega."""

import argparse
import re
import subprocess
import uuid


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def tip(ref):
    row = git("ls-remote", "--refs", "origin", ref)
    if not row:
        return None
    fields = row.split()
    if len(fields) != 2 or fields[1] != ref or not re.fullmatch("[0-9a-f]{40}", fields[0]):
        raise SystemExit("Resposta remota ambígua. Pare.")
    return fields[0]


def read(ref):
    sha = tip(ref)
    if not sha:
        return None, "livre"
    git("fetch", "--quiet", "--no-write-fetch-head", "--no-tags", "origin", sha)
    if git("ls-tree", sha):
        raise SystemExit("A referência contém arquivos. Pare.")
    message = git("show", "-s", "--format=%B", sha)
    if not re.fullmatch(r"lw-reserva-v1 (ativa|livre) [0-9a-f]{32}", message):
        raise SystemExit("Referência desconhecida. Pare e verifique o histórico.")
    return sha, message.split()[1]


def publish(ref, old, state):
    # Cada disputa produz commits distintos, mesmo no mesmo segundo.
    message = f"lw-reserva-v1 {state} {uuid.uuid4().hex}"
    parent = ["-p", old] if old else []
    # A reserva não publica a árvore de trabalho nem o histórico da entrega.
    tree = subprocess.check_output(["git", "mktree"], input="", text=True).strip()
    sha = git("commit-tree", tree, *parent, "-m", message)
    print("Tentativa", sha, flush=True)
    # Apenas avanço normal. Dois filhos do mesmo pai não avançam um ao outro.
    result = subprocess.run(["git", "push", "--quiet", "origin", f"{sha}:{ref}"])
    if result.returncode or tip(ref) != sha:
        raise SystemExit("Publicação não confirmada. Pare e consulte a reserva.")
    print(state, sha)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["consultar", "reservar", "verificar", "liberar", "recuperar"])
    parser.add_argument("issue", type=int)
    parser.add_argument("sha", nargs="?")
    parser.add_argument("--confirmar-parada", action="store_true",
                        help="Confirma que o responsável anterior parou e o registro foi reconciliado.")
    args = parser.parse_args()
    if args.confirmar_parada != (args.action == "recuperar"):
        parser.error("Somente recuperar exige --confirmar-parada.")
    if args.issue < 1 or bool(args.sha) != (args.action in {"verificar", "liberar", "recuperar"}):
        parser.error("Use issue positiva e informe o SHA apenas para verificar, recuperar ou liberar.")
    urls = git("remote", "get-url", "--push", "--all", "origin").splitlines()
    if urls != [git("remote", "get-url", "origin")]:
        raise SystemExit("Origem de leitura e destino de publicação distintos. Pare.")
    ref = f"refs/heads/lw-reservas/{args.issue}"
    old, state = read(ref)
    if args.action == "consultar":
        print(state, old or "-")
    elif args.action == "reservar":
        if state != "livre":
            raise SystemExit("Reserva ativa. Pare.")
        publish(ref, old, "ativa")
    elif state != "ativa" or old != args.sha:
        raise SystemExit("Reserva divergente. Pare.")
    elif args.action == "recuperar":
        # Transição ativa -> ativa sem janela livre entre os responsáveis.
        publish(ref, old, "ativa")
    elif args.action == "verificar":
        print(state, old)
    else:
        publish(ref, old, "livre")


if __name__ == "__main__":
    main()
