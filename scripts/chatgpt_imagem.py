"""Gera imagens no ChatGPT do Chrome do usuario e salva no projeto.

Opera o Chrome pelo agent-desktop (arvore de acessibilidade do Windows/macOS),
sem extensao de navegador: escreve o pedido no campo do ChatGPT, clica em
Enviar, espera a imagem nova, clica no "Copiar imagem" dela e salva a imagem
copiada como JPG otimizado. Nada vai para a pasta Downloads.

Regras do usuario (o ChatGPT percebe automacao quando o padrao parece robo):
  - NUNCA abrir outra janela ou sessao do navegador. No maximo UMA aba nova,
    e so quando a conversa ainda nao estiver aberta.
  - Usar SEMPRE a mesma conversa da oferta. Nada de criar conversa nova a cada
    imagem nem ficar trocando de chat.
  - Ritmo de gente: pausa entre pedidos, e parar no primeiro erro em vez de
    insistir.

Uso:
  python chatgpt_imagem.py "<pedido>" <destino> <nome> [--conversa <link>]
  python chatgpt_imagem.py --lote pedidos.json
  python chatgpt_imagem.py --so-copiar <destino> <nome>     # copia a ultima imagem da conversa
      [--largura 1200] [--espera 180] [--pausa 12]

pedidos.json:
  {"destino": "<pasta>",
   "conversa": "<link da conversa da oferta, opcional>",
   "ficha": "<estilo e personagem; vai so no primeiro pedido da conversa>",
   "imagens": [{"nome": "cena", "pedido": "Imagem 1 (horizontal 16:9): ..."}, ...]}

Cada pedido deve conter "Imagem N (formato)". O usuario precisa estar logado
no ChatGPT no Chrome; se nao estiver, o script avisa e para.
Pre-requisito: npm install -g agent-desktop --allow-scripts=agent-desktop

Copia com varias imagens na conversa: no Windows os botoes "Copiar imagem"
ficam identicos e o clique pela acessibilidade e recusado. Ai o script clica
pela posicao do ULTIMO botao com --headed: o script traz o Chrome para a
frente so naquele instante (outra janela por cima, como o app do Claude, pegava
o clique) e devolve a janela que estava na frente. Testado em dez/2026.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import random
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
COPIADO = ["Copiado", "Copied"]  # nome do botao por alguns segundos depois do clique

ESTADO = Path(tempfile.gettempdir()) / "maquina-chatgpt-janela.txt"


class Falha(Exception):
    pass


# ------------------------------------------------------------------ agent-desktop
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


AD: list[str] | None = None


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
        for m in (ad(*args).get("data") or {}).get("matches") or []:
            if m.get("ref_id") and m.get("name", "").strip().lower() == nome.lower():
                return m["ref_id"]
    return None


def nos(arvore: dict, papel: str, nomes: list[str]) -> list[dict]:
    """Todos os elementos com esse papel e nome, na ordem em que aparecem na pagina."""
    alvo = {n.lower() for n in nomes}
    achados: list[dict] = []

    def andar(no: dict) -> None:
        if no.get("role") == papel and str(no.get("name", "")).strip().lower() in alvo:
            achados.append(no)
        for filho in no.get("children") or []:
            andar(filho)

    andar(arvore)
    return achados


def ler(janela: str, posicoes: bool = False) -> dict:
    args = ["snapshot", "--window-id", janela, "-i", "--compact", "--timeout-ms", "12000"]
    if posicoes:
        args.append("--include-bounds")
    return (ad(*args).get("data") or {}).get("tree") or {}


def esperar(janela: str, papel: str, nomes: list[str], ms: int) -> str | None:
    """Espera um elemento aparecer e devolve o ref dele (sem espera fixa)."""
    r = ad("snapshot", "--window-id", janela, "-i", "--compact", "--timeout-ms", "12000",
           "--wait-for", f"{papel}:{nomes[0]}", "--wait-timeout", str(ms), timeout=ms // 1000 + 60)
    if not r.get("ok"):
        return None
    achados = [n for n in nos((r.get("data") or {}).get("tree") or {}, papel, nomes) if n.get("ref_id")]
    return achados[0]["ref_id"] if achados else None


# ------------------------------------------------------------------ Chrome
def janelas_chrome() -> list[dict]:
    return [w for w in (ad("list-windows").get("data") or []) if "chrome" in w.get("app_name", "").lower()]


def abrir_no_chrome(url: str) -> str | None:
    """Abre a URL numa ABA nova do Chrome do usuario. Nunca abre janela nova."""
    if sys.platform == "win32":
        subprocess.run(["cmd", "/c", "start", "", "chrome", url])
    elif sys.platform == "darwin":
        subprocess.run(["open", "-a", "Google Chrome", url])
    else:
        subprocess.run(["google-chrome", url])
    for _ in range(40):
        time.sleep(0.5)
        focadas = [w for w in janelas_chrome() if w.get("is_focused")]
        if focadas:
            ESTADO.write_text(focadas[0]["id"], encoding="utf-8")
            return focadas[0]["id"]
    return None


def janela_do_chatgpt() -> str:
    """A janela do Chrome cuja aba ativa e a conversa do ChatGPT (a ultima usada primeiro)."""
    janelas = [w for w in janelas_chrome() if not w.get("minimized")]
    guardada = ESTADO.read_text(encoding="utf-8").strip() if ESTADO.exists() else ""
    janelas.sort(key=lambda w: (w["id"] != guardada, not w.get("is_focused")))
    for w in janelas:
        if achar(w["id"], CAMPO, "textfield"):
            ESTADO.write_text(w["id"], encoding="utf-8")
            return w["id"]
    raise Falha("Nao achei a conversa do ChatGPT na aba ativa de nenhuma janela do Chrome. Se o usuario trocou "
                "de aba, peca para ele voltar para a aba do ChatGPT. Se aparecer a tela de login, ele entra na "
                "conta. Janela minimizada nao pode ser lida: restaure.")


def janela_ou_abrir(conversa: str | None) -> str:
    """A aba do ChatGPT que ja esta aberta; so se nao houver, abre UMA aba (na conversa da oferta, se houver)."""
    try:
        return janela_do_chatgpt()
    except Falha:
        janela = abrir_no_chrome(conversa or "https://chatgpt.com/")
        if not janela or not esperar(janela, "textfield", CAMPO, 20000):
            raise Falha("abri uma aba, mas o ChatGPT nao apareceu logado; o usuario entra na conta e voce roda de novo")
        return janela


# ------------------------------------------------------------------ imagem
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
        raise Falha("a imagem nao chegou na area de transferencia; rode so a copia com --so-copiar <destino> <nome>")
    im = im.convert("RGB")
    assinatura = hashlib.sha1(im.tobytes()).hexdigest()
    ultima = Path(tempfile.gettempdir()) / "maquina-ultima-imagem.txt"
    if ultima.exists() and ultima.read_text(encoding="utf-8").strip() == assinatura:
        raise Falha("a imagem copiada e igual a anterior (copiou o botao errado ou a nova nao estava pronta)")
    ultima.write_text(assinatura, encoding="utf-8")
    bruto = Path(tempfile.gettempdir()) / f"maquina-{nome}.png"
    im.save(bruto)
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    destino.mkdir(parents=True, exist_ok=True)
    saida = destino / f"{nome}.jpg"
    im.save(saida, quality=80, optimize=True, progressive=True)
    print(f"ok: {saida} ({im.width}x{im.height}, {saida.stat().st_size // 1024} KB)", flush=True)


def copiar_ultima(janela: str) -> None:
    """Clica no "Copiar imagem" da imagem mais nova da conversa."""
    botoes = nos(ler(janela, posicoes=True), "button", COPIAR)
    if not botoes:
        raise Falha("nao achei o botao Copiar imagem na conversa")
    ultimo = botoes[-1]
    ad("clipboard-clear")
    r = ad("click", ultimo["ref_id"]) if ultimo.get("ref_id") else {"ok": False, "error": {"code": "AMBIGUOUS_TARGET"}}
    if r.get("ok"):
        return
    b = ultimo.get("bounds") or {}
    if (r.get("error") or {}).get("code") == "AMBIGUOUS_TARGET" and b.get("width"):
        # Botoes identicos: so o clique pela posicao escolhe o ultimo.
        x, y = round(b["x"] + b["width"] / 2), round(b["y"] + b["height"] / 2)
        r = ad("mouse-click", "--headed", "--xy", f"{x},{y}")
        if r.get("ok"):
            return
    raise Falha(f"nao consegui copiar: {r.get('error')}")


def copiar_visivel(janela: str) -> bool:
    """Clica (com --headed, pela posicao) no ULTIMO "Copiar imagem" visivel da conversa.

    Dez/2026: o ChatGPT so grava na area de transferencia com gesto real do usuario
    (o clique pela acessibilidade "funciona" mas nao copia) e so mantem na arvore as
    mensagens perto da tela. Por isso: rola ate o fim, espera a rolagem assentar,
    le as posicoes e clica no ultimo botao que esta dentro da janela."""
    rolar = achar(janela, ["Rolar até o final", "Scroll to bottom"], "button")
    if rolar:
        ad("click", rolar)
    time.sleep(3)
    alto = next((w.get("bounds", {}).get("height", 1100) for w in janelas_chrome() if w["id"] == janela), 1100)

    def ultimo_visivel() -> dict | None:
        # Conta tambem o botao que acabou de virar "Copiado": sem ele, o "ultimo" seria o da
        # imagem anterior e a conferencia copiaria a imagem errada (dez/2026).
        bs = [b for b in nos(ler(janela, posicoes=True), "button", COPIAR + COPIADO)
              if (b.get("bounds") or {}).get("width") and 80 < b["bounds"]["y"] < alto - 60]
        return bs[-1]["bounds"] if bs else None

    # So clica com a pagina parada: se o botao mudou de lugar entre duas leituras, a conversa
    # ainda esta rolando (resposta chegando) e o clique cairia em cima da foto, abrindo o editor.
    b = ultimo_visivel()
    time.sleep(1.2)
    b2 = ultimo_visivel()
    if not b or not b2 or abs(b["y"] - b2["y"]) > 2 or abs(b["x"] - b2["x"]) > 2:
        return False
    # O clique e pela posicao na TELA: se outra janela (o app do Claude, por exemplo) estiver por
    # cima do Chrome, ele cai nela. Traz o Chrome para a frente so neste instante e devolve depois.
    antes = next((w["id"] for w in (ad("list-windows").get("data") or []) if w.get("is_focused")), None)
    if antes != janela and not ad("focus-window", "--window-id", janela, "--headed").get("ok"):
        return False
    time.sleep(0.8)
    ad("clipboard-clear")
    ok = bool(ad("mouse-click", "--headed", "--xy", f"{round(b['x'] + b['width'] / 2)},{round(b['y'] + b['height'] / 2)}").get("ok"))
    if antes and antes != janela:
        time.sleep(1.5)  # deixa o ChatGPT gravar a imagem na area de transferencia antes de sair
        ad("focus-window", "--window-id", antes, "--headed")
    return ok


def assinatura_da_copia() -> str | None:
    from PIL import Image, ImageGrab
    for _ in range(20):  # o ChatGPT pode levar alguns segundos para preencher a area de transferencia
        im = ImageGrab.grabclipboard()
        if isinstance(im, Image.Image):
            return hashlib.sha1(im.convert("RGB").tobytes()).hexdigest()
        time.sleep(0.5)
    return None


def gerar(janela: str, pedido: str, destino: Path, nome: str, largura: int, espera: int) -> None:
    """Um pedido na MESMA conversa: escreve, envia, espera a imagem nova, copia e salva.

    Cada imagem tem o seu botao "Copiar imagem" e os das anteriores continuam la:
    conta os botoes antes de enviar, espera aparecer um a mais e copia o ULTIMO.
    """
    t0 = time.time()
    arvore = ler(janela)
    campos = [n for n in nos(arvore, "textfield", CAMPO) if n.get("ref_id")]
    antes = len(nos(arvore, "button", COPIAR))
    if not campos:
        raise Falha("o campo de mensagem do ChatGPT sumiu (aviso por cima? login expirou?)")
    r = ad("set-value", campos[0]["ref_id"], pedido)
    if not r.get("ok"):
        raise Falha(f"nao consegui escrever o pedido: {r.get('error')}")
    enviar = esperar(janela, "button", ENVIAR, 8000)
    if not enviar:
        raise Falha("o botao Enviar nao apareceu")
    r = ad("click", enviar)
    if not r.get("ok"):
        raise Falha(f"nao consegui enviar: {r.get('error')}")
    # A imagem nova e reconhecida pelo conteudo: copia o ultimo "Copiar imagem" visivel e compara
    # com a ultima imagem salva. Enquanto for a antiga (ou nenhuma), a nova ainda nao ficou pronta.
    ultima = Path(tempfile.gettempdir()) / "maquina-ultima-imagem.txt"
    anterior = ultima.read_text(encoding="utf-8").strip() if ultima.exists() else ""
    limite = time.time() + espera
    time.sleep(45)  # imagem nunca sai antes disso; evita cliques a toa
    while time.time() < limite:
        if copiar_visivel(janela):
            sig = assinatura_da_copia()
            if sig and sig != anterior:
                time.sleep(6)  # confirma que nao era uma previa: copia de novo e compara (o "Copiado" volta a "Copiar imagem")
                if copiar_visivel(janela) and assinatura_da_copia() == sig:
                    break
        time.sleep(15)
    else:
        raise Falha(f"a imagem nao ficou pronta em {espera}s (recusa, confirmacao pedida ou limite da conta); "
                    f"leia a conversa antes de tentar de novo")
    salvar_area_de_transferencia(destino, nome, largura)
    print(f"   ({time.time() - t0:.0f}s)", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pedido", nargs="?")
    ap.add_argument("destino", nargs="?")
    ap.add_argument("nome", nargs="?")
    ap.add_argument("--lote", help="JSON com destino, ficha de estilo e a lista de imagens")
    ap.add_argument("--conversa", help="link da conversa do ChatGPT desta oferta, se a aba nao estiver aberta")
    ap.add_argument("--so-copiar", action="store_true", help="nao envia pedido; so copia a ultima imagem")
    ap.add_argument("--largura", type=int, default=1200)
    ap.add_argument("--espera", type=int, default=180, help="segundos maximos esperando cada imagem")
    ap.add_argument("--pausa", type=int, default=12, help="segundos de pausa entre pedidos no lote")
    a = ap.parse_args()

    try:
        if a.lote:
            dados = json.loads(Path(a.lote).read_text(encoding="utf-8"))
            destino = Path(dados["destino"])
            ficha = dados.get("ficha", "").strip()
            imagens = dados["imagens"]
            janela = janela_ou_abrir(a.conversa or dados.get("conversa"))
            feitas, t0 = 0, time.time()
            for n, item in enumerate(imagens, 1):
                if n > 1:
                    time.sleep(a.pausa + random.uniform(0, a.pausa / 2))  # ritmo de gente, nao de robo
                print(f"[{n}/{len(imagens)}] {item['nome']}", flush=True)
                # A ficha vai so no primeiro pedido: depois a conversa ja sabe o estilo.
                pedido = ficha + "\n\n" + item["pedido"] if (n == 1 and ficha) else item["pedido"]
                try:
                    gerar(janela, pedido, destino, item["nome"], a.largura, a.espera)
                    feitas += 1
                except Falha as erro:
                    # Para no primeiro erro: insistir com o ChatGPT e o que parece robo.
                    print(f"   parou: {erro}", flush=True)
                    break
            print(f"lote: {feitas} de {len(imagens)} prontas; {time.time() - t0:.0f}s no total", flush=True)
            sys.exit(0 if feitas == len(imagens) else 1)

        if a.so_copiar:
            destino, nome = (a.pedido, a.destino) if not a.nome else (a.destino, a.nome)
            if not (destino and nome):
                ap.error("--so-copiar <destino> <nome>")
            if not copiar_visivel(janela_do_chatgpt()):
                raise Falha("nao achei o botao Copiar imagem visivel na conversa")
            salvar_area_de_transferencia(Path(destino), nome, a.largura)
            return

        if not (a.pedido and a.destino and a.nome):
            ap.error("informe <pedido> <destino> <nome> ou --lote <json>")
        gerar(janela_ou_abrir(a.conversa), a.pedido, Path(a.destino), a.nome, a.largura, a.espera)
    except Falha as erro:
        sys.exit(str(erro))


if __name__ == "__main__":
    main()
