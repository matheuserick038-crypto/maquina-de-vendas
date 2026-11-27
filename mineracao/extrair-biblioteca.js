// Extrator da Biblioteca de Anúncios da Meta.
// Uso: com uma busca já aberta no navegador, cole o conteúdo inteiro deste arquivo
// na ferramenta javascript_tool (javascript_exec). Devolve JSON com:
//   total     — quantos cards foram lidos
//   anuncios  — um item por card (anúncio)
//   ofertas   — anúncios agrupados por domínio de destino, já pontuados e ordenados
// Ajuste ROLAGENS para ler mais (cada rolagem carrega ~30 cards; 8 ≈ 150-250 cards).

const ROLAGENS = 8;

for (let i = 0; i < ROLAGENS; i++) {
  window.scrollTo(0, document.body.scrollHeight);
  await new Promise(r => setTimeout(r, 1800));
}

const MESES = { jan:0, fev:1, feb:1, mar:2, abr:3, apr:3, mai:4, may:4, jun:5, jul:6,
  ago:7, aug:7, set:8, sep:8, out:9, oct:9, nov:10, dez:11, dic:11, dec:11, ene:0 };

function dataInicio(txt) {
  // PT: "Veiculação iniciada em 24 de ago de 2026" | ES: "Comenzó a circular el 24 ago 2026" | EN: "Started running on Aug 24, 2026"
  let m = txt.match(/(?:iniciada em|circular el)\s+(\d{1,2})\s+(?:de\s+)?([a-zç]{3})[a-zç.]*\s+(?:de\s+)?(\d{4})/i);
  if (m) return new Date(+m[3], MESES[m[2].toLowerCase()] ?? 0, +m[1]);
  m = txt.match(/Started running on\s+([A-Za-z]{3})[a-z]*\s+(\d{1,2}),\s+(\d{4})/);
  if (m) return new Date(+m[3], MESES[m[1].toLowerCase()] ?? 0, +m[2]);
  return null;
}

function destinoReal(href) {
  try {
    const u = new URL(href);
    if (u.hostname.endsWith('facebook.com') && u.pathname === '/l.php') return u.searchParams.get('u') || '';
    return href;
  } catch (e) { return ''; }
}

function dominio(url) {
  try { return new URL(url).hostname.replace(/^www\./, ''); } catch (e) { return ''; }
}

// Acha o card: o maior ancestral que contém UMA única "Identificação da biblioteca".
const RE_ID = /(Identificação da biblioteca|Identificador de la biblioteca|Library ID):\s*(\d+)/;
const marcas = [...document.querySelectorAll('span, div')]
  .filter(el => el.childElementCount === 0 && RE_ID.test(el.textContent));
const cards = new Map();
for (const el of marcas) {
  let card = el;
  while (card.parentElement && (card.parentElement.innerText.match(new RegExp(RE_ID.source, 'g')) || []).length === 1) {
    card = card.parentElement;
  }
  const id = el.textContent.match(RE_ID)[2];
  if (!cards.has(id)) cards.set(id, card);
}

const hoje = new Date();
const CHECKOUTS = /(hotmart|kiwify|eduzz|monetizze|kirvano|perfectpay|cakto|ticto|braip|lastlink|greenn|payt|pepper|yampi|appmax|hubla|doppus|digistore|clickbank|stan\.store|gumroad)/i;
const FISICO = /(shopee|mercadolivre|mercadolibre|amazon\.|aliexpress|magazineluiza|\/products\/|\/produto\/)/i;

const anuncios = [];
for (const [id, card] of cards) {
  const txt = card.innerText;
  const inicio = dataInicio(txt);
  const dias = inicio ? Math.round((hoje - inicio) / 86400000) : null;
  const mv = txt.match(/(\d+)\s+(anúncios usam|anuncios usan|ads use)/i);
  const variacoes = mv ? +mv[1] : 1;
  const links = [...new Set([...card.querySelectorAll('a[href]')].map(a => destinoReal(a.href))
    .filter(u => u && !/facebook\.com|instagram\.com|fb\.me|meta\.com/.test(dominio(u))))];
  const linhas = txt.split('\n').map(s => s.trim()).filter(Boolean);
  const iPat = linhas.findIndex(l => /^(Patrocinado|Patrocinada|Sponsored|Publicidad)$/.test(l));
  const anunciante = iPat > 0 ? linhas[iPat - 1] : '';
  const copy = iPat >= 0 ? linhas.slice(iPat + 1, iPat + 8).join(' ').slice(0, 400) : '';
  const temVideo = !!card.querySelector('video');
  anuncios.push({ id, anunciante, dias, variacoes, temVideo, destino: links[0] || '', dominio: dominio(links[0] || ''), copy,
    url: `https://www.facebook.com/ads/library/?id=${id}` });
}

// Só entra anúncio que leva para SITE. O usuário não trabalha com X1: fica de fora
// WhatsApp, Messenger, Direct, perfil do Instagram, bot de chat e anúncio sem link.
const NAO_E_SITE = /(whatsapp|wa\.me|m\.me|messenger|instagram\.com|chatweb|typebot|manychat|botconversa|zap\.|linktr\.ee)/i;
const descartadosX1 = anuncios.filter(a => !a.dominio || NAO_E_SITE.test(a.destino)).length;

const grupos = {};
for (const a of anuncios) {
  if (!a.dominio || NAO_E_SITE.test(a.destino)) continue;
  (grupos[a.dominio] ||= []).push(a);
}

const ofertas = Object.entries(grupos).map(([chave, ads]) => {
  const maxDias = Math.max(...ads.map(a => a.dias ?? 0));
  const totalVariacoes = ads.reduce((s, a) => s + a.variacoes, 0);
  const anunciantes = [...new Set(ads.map(a => a.anunciante))];
  const destinos = ads.map(a => a.destino).join(' ');
  const sinais = [];
  if (CHECKOUTS.test(destinos)) sinais.push('checkout-direto');
  if (FISICO.test(destinos)) sinais.push('produto-fisico');
  if (/quiz/i.test(destinos)) sinais.push('quiz');
  const copies = ads.map(a => a.copy).join(' ');
  if (/\b(pdf|e-?book|guia|apostila|planilha|m[eé]todo|protocolo|acesso (imediato|vital[ií]cio)|garantia|pagamento [uú]nico|R\$\s?\d{1,2}[,.]\d{2}|€\s?\d{1,2}[,.]\d{2}|\d{1,2}[,.]\d{2}\s?€)/i.test(copies)) sinais.push('cara-de-infoproduto');
  if (/(cl[ií]nica|consult[oó]rio|agende|agendamento|avalia[cç][aã]o gratuita|CRM|CREFITO|fale com)/i.test(copies)) sinais.push('servico-local');
  // Pontuação provisória (a ordem final vem da contagem por domínio, etapa 4).
  const pontos = Math.round(Math.min(maxDias, 180) / 10 + totalVariacoes * 2 + ads.length * 3);
  const melhor = ads.slice().sort((a, b) => (b.dias ?? 0) - (a.dias ?? 0))[0];
  return { chave, pontos, anunciosAtivos: ads.length, totalVariacoes, maxDias, anunciantes, sinais,
    destino: melhor.destino.slice(0, 160), exemplo: melhor.url, copy: melhor.copy.slice(0, 220), temVideo: ads.some(a => a.temVideo) };
}).sort((a, b) => b.pontos - a.pontos);

// Saída enxuta: só as ofertas agrupadas (a lista anúncio a anúncio estoura o contexto).
JSON.stringify({ total: anuncios.length, descartadosX1, ofertas: ofertas.slice(0, 25) });
