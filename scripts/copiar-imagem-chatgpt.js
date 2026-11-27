// Copia UMA imagem gerada no ChatGPT para a area de transferencia, sem baixar
// arquivo (nao enche a pasta Downloads nem abre janela de download).
// Uso, na javascript_tool do Chrome do usuario, com a aba da conversa aberta:
//   1. window.__imagemN = 3   (o numero do pedido "Imagem 3 (...)")
//   2. cole este arquivo inteiro
//   3. no shell: python preparar_imagens.py <destino> --area-de-transferencia <nome>
// Repita para cada imagem. A imagem precisa estar carregada na tela: se o
// script disser que nao achou, role a conversa ate ela e rode de novo.

function rotuloAntes(img) {
  // Ultimo "Imagem N (" no texto da pagina antes da imagem. Nao depende da
  // estrutura interna do ChatGPT, que muda com frequencia.
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let achado = null, n;
  while ((n = w.nextNode())) {
    if (!(n.compareDocumentPosition(img) & Node.DOCUMENT_POSITION_FOLLOWING)) break;
    const m = n.nodeValue.match(/\bimagem\s*(\d{1,2})\s*\(/i);
    if (m) achado = Number(m[1]);
  }
  return achado;
}

const alvo = window.__imagemN;
const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth >= 512 && i.src.startsWith('blob:'));
const img = alvo == null ? imgs[imgs.length - 1] : imgs.find(i => rotuloAntes(i) === Number(alvo));

let resultado;
if (!img) {
  resultado = `nao achei a Imagem ${alvo} na tela; role a conversa ate ela e rode de novo`;
} else {
  const blob = await fetch(img.src).then(r => r.blob());
  let png = blob;
  if (blob.type !== 'image/png') {              // a area de transferencia so aceita PNG
    const bmp = await createImageBitmap(blob);
    const c = document.createElement('canvas');
    c.width = bmp.width; c.height = bmp.height;
    c.getContext('2d').drawImage(bmp, 0, 0);
    png = await new Promise(r => c.toBlob(r, 'image/png'));
  }
  try {
    window.focus();
    await navigator.clipboard.write([new ClipboardItem({ 'image/png': png })]);
    resultado = `copiada Imagem ${alvo ?? '(ultima)'}: ${img.naturalWidth}x${img.naturalHeight}`;
  } catch (e) {
    resultado = 'erro ao copiar: ' + e.message + ' (deixe a aba do ChatGPT em primeiro plano e tente de novo)';
  }
}
resultado;
