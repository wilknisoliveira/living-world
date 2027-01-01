"""Valida skills e referências Markdown locais sem acessar a rede."""

import re
from functools import cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
AGENTS = ROOT / "AGENTS.md"
parser = MarkdownIt("commonmark").enable("table")
errors = []


def error(path, message):
    errors.append(f"{path.relative_to(ROOT)}: {message}")


@cache
def tokens(path):
    text = path.read_text(encoding="utf-8")
    if path.name == "SKILL.md":
        match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
        if not match:
            error(path, "frontmatter ausente ou incompleto")
            return []
        try:
            data = yaml.safe_load(match[1])
        except yaml.YAMLError as exc:
            error(path, f"YAML inválido: {exc}")
            return []
        if not isinstance(data, dict):
            error(path, "esperado um mapa YAML")
            return []
        if data.get("name") != path.parent.name:
            error(path, "name deve corresponder ao diretório")
        if not isinstance(data.get("description"), str) or not data["description"].strip():
            error(path, "description vazia ou inválida")
        text = text[match.end():]
        if not text.strip():
            error(path, "instruções ausentes")
    return parser.parse(text)


@cache
def anchors(path):
    result = set()
    items = tokens(path)
    for index, item in enumerate(items):
        if item.type != "heading_open":
            continue
        title = "".join(t.content for t in items[index + 1].children)
        slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        candidate = slug
        count = 0
        while candidate in result:
            count += 1
            candidate = f"{slug}-{count}"
        result.add(candidate)
    return result


def check_links(path):
    targets = set()
    for item in tokens(path):
        for child in item.children or []:
            if child.type not in {"link_open", "image"}:
                continue
            href = child.attrGet("href") or child.attrGet("src") or ""
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            name = unquote(url.path)
            base = ROOT if name.startswith("/") else path.parent
            target = (base / name.lstrip("/")).resolve() if name else path
            if not target.is_relative_to(ROOT) or not target.exists():
                error(path, f"destino local inválido: {href}")
                continue
            targets.add(target)
            if url.fragment and target.suffix == ".md" and unquote(url.fragment) not in anchors(target):
                error(path, f"âncora ausente: {href}")
    return targets


def main():
    required = {ROOT / p for p in ("README.md", "LICENSE", "docs/fluxo-de-trabalho.md")}
    skills = [p / "SKILL.md" for p in SKILLS.iterdir() if p.is_dir()]
    if not skills:
        error(SKILLS, "nenhuma skill encontrada")
    files = {
        AGENTS, ROOT / "README.md", *skills, *SKILLS.rglob("*.md"),
        *(ROOT / "docs").rglob("*.md"), *(ROOT / ".github").rglob("*.md"),
    }
    for path in sorted(files):
        if not path.is_file() or not path.resolve().is_relative_to(ROOT):
            error(path, "arquivo ausente ou fora do repositório")
            continue
        targets = check_links(path)
        if path == AGENTS:
            for missing in sorted(required - targets):
                error(path, f"leitura obrigatória sem link: {missing.relative_to(ROOT)}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {len(skills)} skills e {len(files)} arquivos Markdown verificados.")


if __name__ == "__main__":
    main()
