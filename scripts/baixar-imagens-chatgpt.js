// Baixa as imagens geradas que estao VISIVEIS na conversa do ChatGPT aberta.
// Uso: cole este arquivo inteiro na javascript_tool do Chrome do usuario, com a
// aba da conversa em primeiro plano. Rode de novo depois de rolar a conversa:
// o ChatGPT so mantem no DOM as mensagens perto da tela, e o script lembra o
// que ja baixou (window.__baixadas) para nao repetir.
//
// Nome do arquivo: o numero vem do pedido do usuario logo antes da imagem
// ("Imagem 3 (...)" -> img-03.png). Por isso cada pedido deve comecar com
// "Imagem N". Sem esse rotulo, usa a ordem em que as imagens aparecem.
//
// O Chrome pode pedir para confirmar cada download (ou "varios downloads").
// Os bytes ja ficam em ~/Downloads como .tmp com o tamanho final; o script
// preparar_imagens.py --downloads pega de la pelo tamanho que este script
// devolve, mesmo que o usuario cancele as janelas depois.

window.__baixadas = window.__baixadas || {};
const PREFIXO = (window.__prefixoImagens || "img");

function rotuloAntes(img) {
  // Sobe ate o turno da conversa e procura, nos turnos anteriores, o ultimo
  // pedido do usuario com "Imagem N".
  const turnos = [...document.querySelectorAll('article, [data-testid^="conversation-turn"]')];
  const meu = turnos.findIndex(t => t.contains(img));
  for (let i = meu; i >= 0; i--) {
    const t = turnos[i];
    const doUsuario = t.querySelector('[data-message-author-role="user"]') || (t.getAttribute('data-turn') === 'user' ? t : null);
    if (!doUsuario) continue;
    const m = (doUsuario.innerText || "").match(/imagem\s*(\d{1,2})/i);
    if (m) return Number(m[1]);
  }
  return null;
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
