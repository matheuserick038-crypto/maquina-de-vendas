"""Pega a chave da API do Pixabay no Chrome do usuario e grava no .env do kit.

Abre pixabay.com/api/docs/ numa aba do Chrome que ja esta aberto (onde o usuario ja
esta logado), le a pagina pelo agent-desktop e grava PIXABAY_API_KEY em
~/.config/editar-criativo/.env. A chave nunca aparece na saida: so os 4 ultimos
caracteres, para conferencia.

Uso:
  python chave_pixabay.py            # abre, le e grava
  python chave_pixabay.py --testar   # so diz se achou, sem gravar

Se o usuario nao estiver logado, o script para e diz para ele entrar (ou criar
a conta gratis) na janela que abriu. Login e cadastro sao com ele: o script nao
preenche e-mail, senha nem codigo.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chatgpt_imagem import abrir_no_chrome, ad  # noqa: E402

URL = "https://pixabay.com/api/docs/"
ENV = Path.home() / ".config" / "editar-criativo" / ".env"
# Formato das chaves do Pixabay: numero, hifen, 32 caracteres hexadecimais.
PADRAO = re.compile(r"\b\d{5,10}-[0-9a-f]{28,40}\b")


def textos(no: dict, saida: list[str]) -> list[str]:
    for campo in ("name", "value", "description"):
        if no.get(campo):
            saida.append(str(no[campo]))
    for filho in no.get("children") or []:
        textos(filho, saida)
    return saida


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()

    janela = abrir_no_chrome(URL)
    if not janela:
        sys.exit("Nao consegui abrir o Chrome.")
    r = ad("snapshot", "--window-id", janela, "--compact", "--timeout-ms", "20000")
    tudo = "\n".join(textos((r.get("data") or {}).get("tree") or {}, []))
    achada = PADRAO.search(tudo)
    if not achada:
        if re.search(r"login to see your API key|fa[cç]a login|entre para ver", tudo, re.I):
            sys.exit("O Chrome nao esta logado no Pixabay. Peca ao usuario para entrar (ou criar a conta gratis) "
                     "na janela do Pixabay que abriu, e rode este script de novo.")
        sys.exit("Nao achei a chave na pagina (talvez ainda carregando). Rode de novo em alguns segundos.")
    chave = achada.group(0)
    if a.testar:
        print(f"chave encontrada (termina em ...{chave[-4:]}); nada gravado")
        return

    ENV.parent.mkdir(parents=True, exist_ok=True)
    linhas = ENV.read_text(encoding="utf-8").splitlines() if ENV.exists() else []
    linhas = [l for l in linhas if not l.startswith("PIXABAY_API_KEY=")] + [f"PIXABAY_API_KEY={chave}"]
    ENV.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"PIXABAY_API_KEY gravada em {ENV} (termina em ...{chave[-4:]}). Pode fechar a janela do Pixabay.")


if __name__ == "__main__":
    main()
