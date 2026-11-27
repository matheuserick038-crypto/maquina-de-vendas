"""Gera uma imagem no ChatGPT do Chrome do usuario e salva no projeto.

Opera o Chrome pelo agent-desktop (arvore de acessibilidade do Windows/macOS),
sem extensao de navegador e sem mexer no mouse: escreve o pedido no campo do
ChatGPT, clica em Enviar, espera a imagem ficar pronta, clica no botao
"Copiar imagem" do proprio ChatGPT e salva a imagem copiada como JPG otimizado.
Nada vai para a pasta Downloads.

Uso:
  python chatgpt_imagem.py --abrir                       # abre chatgpt.com num chat novo
  python chatgpt_imagem.py "<pedido>" <destino> <nome>   # um pedido = uma imagem
      [--largura 1200] [--espera 180]

Cada pedido deve conter "Imagem N (formato)". O usuario precisa estar logado
no ChatGPT no Chrome; se nao estiver, o script avisa e para.
Pre-requisito: npm install -g agent-desktop --allow-scripts=agent-desktop
"""
from __future__ import annotations

import argparse
import json
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

# Rotulos da interface do ChatGPT/Chrome, em portugues e ingles.
CAMPO = ["Pergunte ao ChatGPT", "Pergunte alguma coisa", "Ask anything", "Message ChatGPT"]
ENVIAR = ["Enviar", "Enviar prompt", "Send prompt", "Send"]
COPIAR = ["Copiar imagem", "Copy image"]


def binario() -> list[str]:
    """Caminho do agent-desktop. No Windows o npm cria um .cmd, que o subprocess nao
    roda direto: usa o executavel nativo que o pacote instala ao lado."""
    caminho = shutil.which("agent-desktop")
    if not caminho:
        sys.exit("agent-desktop nao encontrado. Instale: npm install -g agent-desktop --allow-scripts=agent-desktop")
    if caminho.lower().endswith((".cmd", ".ps1", ".bat")):
        nativos = sorted((Path(caminho).parent / "node_modules" / "agent-desktop" / "bin").glob(
            "agent-desktop-win32-*.exe"))
        nativo = next((n for n in nativos if ("arm64" in n.name) == ("ARM" in platform.machine().upper())), None)
        return [str(nativo)] if nativo else ["cmd", "/c", caminho]
    return [caminho]


AD = None


def ad(*args: str, timeout: int = 200) -> dict:
    """Roda um comando do agent-desktop e devolve o envelope JSON."""
    global AD
    AD = AD or binario()
    saida = subprocess.run([*AD, *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout).stdout
    try:
        return json.loads(saida.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return {"ok": False, "error": {"code": "SAIDA_INVALIDA", "message": saida[:300]}}


def achar(janela: str, nomes: list[str], papel: str | None = None) -> str | None:
    for nome in nomes:
        args = ["find", "--window-id", janela, "--name", nome, "--timeout-ms", "12000"]
        if papel:
            args += ["--role", papel]
        r = ad(*args)
        for m in (r.get("data") or {}).get("matches") or []:
            if m.get("ref_id") and m.get("name", "").strip().lower() == nome.lower():
                return m["ref_id"]
    return None


ESTADO = Path(tempfile.gettempdir()) / "maquina-chatgpt-janela.txt"


def janelas_chrome() -> list[dict]:
    return [w for w in (ad("list-windows").get("data") or []) if "chrome" in w.get("app_name", "").lower()]


def abrir_no_chrome(url: str) -> str | None:
    """Abre a URL numa JANELA NOVA do Chrome do usuario (onde ele ja esta logado).

    Janela propria, e nao aba: o accessibility so enxerga a aba ativa de cada
    janela, e o usuario pode estar usando o Chrome ao mesmo tempo. Devolve o id
    da janela nova e guarda em ESTADO para os proximos pedidos.
    """
    antes = {w["id"] for w in janelas_chrome()}
    if sys.platform == "win32":
        subprocess.run(["cmd", "/c", "start", "", "chrome", "--new-window", url])
    elif sys.platform == "darwin":
        subprocess.run(["open", "-na", "Google Chrome", "--args", "--new-window", url])
    else:
        subprocess.run(["google-chrome", "--new-window", url])
    for _ in range(20):
        time.sleep(1)
        novas = [w for w in janelas_chrome() if w["id"] not in antes]
        if novas:
            ESTADO.write_text(novas[0]["id"], encoding="utf-8")
            time.sleep(4)  # a pagina ainda carrega
            return novas[0]["id"]
    return None


def janela_do_chatgpt() -> str:
    """A janela do ChatGPT: a que este script abriu (se ainda existe), senao qualquer
    janela do Chrome cuja aba ativa tenha o campo de mensagem do ChatGPT."""
    janelas = [w for w in janelas_chrome() if not w.get("minimized")]
    guardada = ESTADO.read_text(encoding="utf-8").strip() if ESTADO.exists() else ""
    janelas.sort(key=lambda w: (w["id"] != guardada, not w.get("is_focused")))
    for w in janelas:
        if achar(w["id"], CAMPO, "textfield"):
            return w["id"]
    sys.exit("Nao achei o ChatGPT aberto e logado no Chrome. Rode com --abrir (abre numa janela propria); se "
             "aparecer a tela de login, o usuario entra na conta dele e voce roda de novo. Se a janela foi "
             "minimizada, restaure-a: o Windows nao deixa ler janela minimizada.")


def salvar_area_de_transferencia(destino: Path, nome: str, largura: int) -> None:
    try:
        from PIL import Image, ImageGrab
    except ImportError:
        sys.exit("Falta o Pillow: python -m pip install pillow")
    im = None
    for _ in range(10):  # o ChatGPT demora um instante para preencher a area de transferencia
        im = ImageGrab.grabclipboard()
        if isinstance(im, Image.Image):
            break
        time.sleep(0.5)
    if not isinstance(im, Image.Image):
        sys.exit("A imagem nao chegou na area de transferencia. Rode de novo so a copia: "
                 "python chatgpt_imagem.py --so-copiar <destino> <nome>")
    im = im.convert("RGB")
    bruto = Path(tempfile.gettempdir()) / f"maquina-{nome}.png"
    im.save(bruto)
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    destino.mkdir(parents=True, exist_ok=True)
    saida = destino / f"{nome}.jpg"
    im.save(saida, quality=80, optimize=True, progressive=True)
    print(f"ok: {saida} ({im.width}x{im.height}, {saida.stat().st_size // 1024} KB); original em {bruto}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pedido", nargs="?")
    ap.add_argument("destino", nargs="?")
    ap.add_argument("nome", nargs="?")
    ap.add_argument("--abrir", action="store_true", help="abre chatgpt.com no Chrome (chat novo)")
    ap.add_argument("--so-copiar", action="store_true", help="nao envia pedido; so copia a ultima imagem")
    ap.add_argument("--largura", type=int, default=1200)
    ap.add_argument("--espera", type=int, default=180, help="segundos maximos esperando a imagem")
    a = ap.parse_args()

    if a.abrir:
        abrir_no_chrome("https://chatgpt.com/")
        time.sleep(6)
        print(f"aberto; janela {janela_do_chatgpt()}")
        if not a.pedido:
            return

    if a.so_copiar and a.pedido and not a.nome:   # --so-copiar <destino> <nome>
        a.pedido, a.destino, a.nome = None, a.pedido, a.destino
    if not (a.destino and a.nome) or not (a.pedido or a.so_copiar):
        ap.error("informe <pedido> <destino> <nome> (ou --so-copiar <destino> <nome>)")

    janela = janela_do_chatgpt()

    if not a.so_copiar:
        campo = achar(janela, CAMPO, "textfield")
        r = ad("set-value", campo, a.pedido)
        if not r.get("ok"):
            sys.exit(f"nao consegui escrever o pedido: {r.get('error')}")
        time.sleep(0.8)
        enviar = achar(janela, ENVIAR, "button")
        if not enviar:
            sys.exit("o botao Enviar nao apareceu; confira se o ChatGPT esta pronto (sem aviso por cima)")
        r = ad("click", enviar)
        if not r.get("ok"):
            sys.exit(f"nao consegui enviar: {r.get('error')}")
        time.sleep(6)  # o botao de copiar da imagem anterior some quando a nova resposta comeca
        r = ad("snapshot", "--window-id", janela, "-i", "--compact", "--timeout-ms", "12000",
               "--wait-for", f"button:{COPIAR[0]}", "--wait-timeout", str(a.espera * 1000),
               timeout=a.espera + 60)
        if not r.get("ok"):
            sys.exit(f"a imagem nao ficou pronta em {a.espera}s (o ChatGPT pode ter recusado o pedido ou "
                     f"atingido o limite). Veja a conversa. {r.get('error', {}).get('code', '')}")

    ad("clipboard-clear")
    copiar = achar(janela, COPIAR, "button")
    if not copiar:
        sys.exit("nao achei o botao Copiar imagem; ele so aparece na ultima resposta do ChatGPT")
    r = ad("click", copiar)
    if not r.get("ok"):
        sys.exit(f"nao consegui copiar: {r.get('error')}")
    salvar_area_de_transferencia(Path(a.destino), a.nome, a.largura)


if __name__ == "__main__":
    main()
