#!/usr/bin/env python3
"""Deixa um PDF (ex.: exportado do Canva) inteiro clicável e mais leve.

Uso: python pdf_link.py entrada.pdf saida.pdf https://destino [--qualidade 72]

- Acrescenta, em cada página, um link do tamanho da página (os links que já existem
  continuam, por cima dele).
- Recomprime em JPEG só a COR das imagens grandes. A transparência do Canva fica numa
  máscara separada (/SMask) e é mantida: converter a imagem inteira para RGB pelo Pillow
  apaga a máscara e deixa caixas pretas na página.
- Imprime o tamanho final e quantos links cada página tem.
"""
from __future__ import annotations

import argparse
import io
from pathlib import Path

from PIL import Image
from pypdf import PdfWriter
from pypdf.annotations import Link
from pypdf.generic import NameObject


def _modo(cs) -> str | None:
    if isinstance(cs, str):
        return {"/DeviceRGB": "RGB", "/DeviceGray": "L"}.get(cs)
    if cs and cs[0] == "/ICCBased":
        return {3: "RGB", 1: "L"}.get(cs[1].get_object().get("/N"))
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("url")
    ap.add_argument("--qualidade", type=int, default=72)
    a = ap.parse_args()

    w = PdfWriter(clone_from=a.entrada)
    vistos: set[int] = set()
    for n, p in enumerate(w.pages):
        xo = p.get("/Resources", {}).get("/XObject", {})
        for k in xo:
            o = xo[k].get_object()
            if o.get("/Subtype") != "/Image" or id(o) in vistos:
                continue
            vistos.add(id(o))
            modo = _modo(o.get("/ColorSpace"))
            if len(o._data) < 20000 or o.get("/BitsPerComponent") != 8 or not modo:
                continue
            im = Image.frombytes(modo, (o["/Width"], o["/Height"]), o.get_data())
            b = io.BytesIO()
            im.save(b, "JPEG", quality=a.qualidade, optimize=True)
            o._data = b.getvalue()
            o[NameObject("/Filter")] = NameObject("/DCTDecode")
            if "/DecodeParms" in o:
                del o["/DecodeParms"]
        mb = p.mediabox
        rect = (float(mb.left), float(mb.bottom), float(mb.right), float(mb.top))
        w.add_annotation(n, Link(rect=rect, url=a.url, border=[0, 0, 0]))
        p.compress_content_streams()
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    w.write(a.saida)

    import pymupdf
    d = pymupdf.open(a.saida)
    print(f"{a.saida}: {Path(a.saida).stat().st_size // 1024} KB")
    for i, pg in enumerate(d):
        print(f"  página {i + 1}: {len(pg.get_links())} links")


if __name__ == "__main__":
    main()
