"""Prepara as imagens geradas no ChatGPT para a pagina de vendas.

Tres jeitos de achar a imagem:

  0. Da area de transferencia (o jeito recomendado: nada vai para Downloads).
     Depois de copiar a imagem com copiar-imagem-chatgpt.js:
       python preparar_imagens.py <destino> --area-de-transferencia cena

  1. Pastas/arquivos PNG ou JPG que voce indicar:
       python preparar_imagens.py <destino> a.png b.png --nomes cena,fase-1

  2. Direto da pasta Downloads, pelo tamanho em bytes que o
     baixar-imagens-chatgpt.js devolveu (funciona mesmo quando o Chrome deixou
     o download como .tmp esperando confirmacao):
       python preparar_imagens.py <destino> --downloads 2043625:cena 2408540:fase-1

Saida: <destino>/<nome>.jpg com LARGURA px (padrao 1200), qualidade 80,
progressivo, e uma folha de contato na pasta temporaria do sistema (o caminho
sai no fim) para conferir com o Read que cada nome caiu na imagem certa.
Os originais nao sao apagados.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Falta o Pillow: python -m pip install pillow")


def achar_nos_downloads(pares: list[str]) -> list[tuple[Path, str]]:
    pasta = Path.home() / "Downloads"
    candidatos = [p for p in pasta.iterdir() if p.is_file() and p.suffix.lower() in {".tmp", ".png", ".crdownload"}]
    achados = []
    for par in pares:
        bytes_txt, _, nome = par.partition(":")
        alvo = int(bytes_txt)
        iguais = sorted((p for p in candidatos if p.stat().st_size == alvo), key=lambda p: p.stat().st_mtime, reverse=True)
        if not iguais:
            print(f"!! nao achei arquivo com {alvo} bytes em {pasta} (para '{nome}')")
            continue
        achados.append((iguais[0], nome or iguais[0].stem))
    return achados


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("destino")
    ap.add_argument("arquivos", nargs="*")
    ap.add_argument("--nomes", help="nomes de saida, separados por virgula, na ordem dos arquivos")
    ap.add_argument("--downloads", nargs="*", metavar="BYTES:NOME")
    ap.add_argument("--area-de-transferencia", metavar="NOME", help="salva a imagem copiada com esse nome")
    ap.add_argument("--largura", type=int, default=1200)
    ap.add_argument("--qualidade", type=int, default=80)
    a = ap.parse_args()

    destino = Path(a.destino)
    destino.mkdir(parents=True, exist_ok=True)

    itens: list[tuple[Path, str]] = []
    if a.area_de_transferencia:
        from PIL import ImageGrab
        copiada = ImageGrab.grabclipboard()
        if not isinstance(copiada, Image.Image):
            sys.exit("A area de transferencia nao tem imagem. Rode o copiar-imagem-chatgpt.js de novo.")
        temp = Path(tempfile.gettempdir()) / f"maquina-{a.area_de_transferencia}.png"
        copiada.save(temp)
        itens.append((temp, a.area_de_transferencia))
    if a.downloads:
        itens += achar_nos_downloads(a.downloads)
    nomes = a.nomes.split(",") if a.nomes else []
    for i, arq in enumerate(a.arquivos):
        p = Path(arq)
        itens.append((p, nomes[i] if i < len(nomes) else p.stem))

    if not itens:
        sys.exit("Nenhuma imagem para preparar.")

    prontas = []
    for origem, nome in itens:
        im = Image.open(origem).convert("RGB")
        if im.width > a.largura:
            im = im.resize((a.largura, round(im.height * a.largura / im.width)), Image.LANCZOS)
        saida = destino / f"{nome}.jpg"
        im.save(saida, quality=a.qualidade, optimize=True, progressive=True)
        prontas.append(im)
        print(f"{saida.name}: {im.width}x{im.height}, {saida.stat().st_size // 1024} KB  <- {origem.name}")

    # Folha de contato para conferencia visual.
    alt = 220
    miniaturas = [im.resize((round(im.width * alt / im.height), alt)) for im in prontas]
    folha = Image.new("RGB", (sum(m.width for m in miniaturas) + 8 * len(miniaturas), alt), "white")
    x = 0
    for m in miniaturas:
        folha.paste(m, (x, 0))
        x += m.width + 8
    # Fora da pasta de destino, para a folha nao ir parar no site publicado.
    contato = Path(tempfile.gettempdir()) / "maquina-de-vendas-contato.jpg"
    folha.save(contato, quality=70)
    print(f"folha de contato: {contato} (confira com o Read antes de usar as imagens)")


if __name__ == "__main__":
    main()
