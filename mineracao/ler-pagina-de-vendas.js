// Lê uma página de vendas aberta no navegador e devolve os sinais de oferta low ticket.
// Uso: abra a URL de destino do anúncio numa aba (preview_start com url) e cole este
// arquivo inteiro na ferramenta javascript_tool, passando o tabId dessa aba.

await new Promise(r => setTimeout(r, 2500));
window.scrollTo(0, document.documentElement.scrollHeight);
await new Promise(r => setTimeout(r, 1500));

const t = document.body.innerText;
const PLATAFORMAS = /(hotmart|kiwify|eduzz|monetizze|kirvano|perfectpay|cakto|ticto|braip|lastlink|greenn|payt|pepper|yampi|appmax|hubla|doppus|digistore|clickbank|gumroad|stripe|checkout|pay\.)/i;
const links = [...new Set([...document.querySelectorAll('a[href], button[onclick], form[action]')]
  .map(el => el.href || el.getAttribute('onclick') || el.action || '')
  .filter(h => PLATAFORMAS.test(h)))];
const plataforma = (links.join(' ').match(PLATAFORMAS) || [''])[0].replace(/\.$/, '');

const precos = [...new Set(t.match(/(R\$|€|US\$|\$|CLP)\s?\d{1,3}(\.\d{3})*([.,]\d{2})?|\d{1,4}[.,]\d{2}\s?€/g) || [])];
const parcelado = (t.match(/\d{1,2}\s?x\s?(de\s)?(R\$|€|\$)\s?\d+[.,]\d{2}/i) || [''])[0];

const achar = re => (t.match(re) || [''])[0].replace(/\s+/g, ' ').trim();

JSON.stringify({
  url: location.href,
  titulo: document.title,
  headline: t.split('\n').map(s => s.trim()).filter(s => s.length > 15).slice(0, 3).join(' | ').slice(0, 300),
  precos: precos.slice(0, 12),
  parcelado,
  plataforma,
  checkouts: links.slice(0, 5),
  garantia: achar(/garant[ií]a[^.\n]{0,70}/i),
  formato: achar(/(pdf|e-?book|apostila|v[ií]deo-?aulas?|aplicativo|app|planilha|guia|curso online|[aá]rea de membros)[^.\n]{0,60}/i),
  bonus: (t.match(/b[oô]nus[^\n]{0,80}/gi) || []).slice(0, 6),
  orderBump: /order bump|adicione tamb[eé]m|leve tamb[eé]m|oferta especial|sim, eu quero adicionar/i.test(t),
  depoimentos: (t.match(/depoimento|avalia[cç][oõ]es|o que (dizem|falam)|resultados reais/gi) || []).length,
  escassez: achar(/(s[oó] hoje|[uú]ltimas vagas|oferta (acaba|termina|expira)|restam \d+|tempo limitado)[^.\n]{0,40}/i),
  tamanhoTexto: t.length
});
