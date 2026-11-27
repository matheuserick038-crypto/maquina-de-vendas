// Baixa as imagens geradas que estao VISIVEIS na conversa do ChatGPT aberta.
// Uso: cole este arquivo inteiro na javascript_tool do Chrome do usuario, com a
// aba da conversa em primeiro plano. Rode de novo depois de rolar a conversa:
// o ChatGPT so mantem no DOM as mensagens perto da tela, e o script lembra o
// que ja baixou (window.__baixadas) para nao repetir.
//
// Nome do arquivo: o numero vem do pedido do usuario logo antes da imagem
// ("Imagem 3 (...)" -> img-03.png). Por isso cada pedido deve conter
// "Imagem N (" (com o parentese do formato). Sem esse rotulo, usa a ordem.
// Prefixo opcional: window.__prefixoImagens = "pagina" antes de colar.
//
// O Chrome pode pedir para confirmar cada download (ou "varios downloads").
// Os bytes ja ficam em ~/Downloads como .tmp com o tamanho final; o script
// preparar_imagens.py --downloads pega de la pelo tamanho que este script
// devolve, mesmo que o usuario cancele as janelas depois.

window.__baixadas = window.__baixadas || {};
const PREFIXO = (window.__prefixoImagens || "img");

function rotuloAntes(img) {
  // Percorre o texto da pagina em ordem e guarda o ultimo "Imagem N (" que
  // aparece ANTES da imagem. Nao depende da estrutura interna do ChatGPT, que
  // muda com frequencia (testado em nov/2026, quando ja nao havia <article>
  // nem data-message-author-role). Por isso todo pedido deve ter "Imagem N (".
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let achado = null, n;
  while ((n = w.nextNode())) {
    if (!(n.compareDocumentPosition(img) & Node.DOCUMENT_POSITION_FOLLOWING)) break;
    const m = n.nodeValue.match(/\bimagem\s*(\d{1,2})\s*\(/i);
    if (m) achado = Number(m[1]);
  }
  return achado;
}

const imgs = [...document.querySelectorAll('img')]
  .filter(i => i.naturalWidth >= 512 && i.src.startsWith('blob:'))
  .sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);

const vistos = new Set();
const feitos = [];
let ordem = Object.keys(window.__baixadas).length;
for (const img of imgs) {
  if (vistos.has(img.src)) continue;           // a mesma imagem aparece duplicada (fundo desfocado)
  vistos.add(img.src);
  const n = rotuloAntes(img);
  const chave = n !== null ? "n" + n : img.src;
  if (window.__baixadas[chave]) continue;
  const blob = await fetch(img.src).then(r => r.blob());
  const num = n !== null ? n : ++ordem;
  const nome = `${PREFIXO}-${String(num).padStart(2, "0")}.png`;
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = nome;
  document.body.appendChild(a); a.click(); a.remove();
  window.__baixadas[chave] = { nome, bytes: blob.size, tamanho: img.naturalWidth + "x" + img.naturalHeight };
  feitos.push(window.__baixadas[chave]);
  await new Promise(r => setTimeout(r, 1200));
}

JSON.stringify({ baixadasAgora: feitos, totalBaixadas: Object.values(window.__baixadas) });
