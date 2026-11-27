// Conta os anúncios ativos de UMA oferta, buscando pelo domínio da página de vendas.
// Uso: abra na aba da Biblioteca a URL
//   https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&q=<DOMINIO>&search_type=keyword_unordered&media_type=all
// e cole este arquivo inteiro na javascript_tool.
// Devolve: anúncios ativos (contador da Biblioteca), anúncio mais antigo ainda ativo (dias),
// variações, anunciantes (vários = afiliados) e o ID da página do anunciante principal.

await new Promise(r => setTimeout(r, 3000));
for (let i = 0; i < 4; i++) {
  window.scrollTo(0, document.body.scrollHeight);
  await new Promise(r => setTimeout(r, 1600));
}

const t = document.body.innerText;
const resultados = (t.match(/~?([\d.]+)\s+resultados?/) || [])[1];
const MESES = { jan:0, fev:1, mar:2, abr:3, mai:4, jun:5, jul:6, ago:7, set:8, out:9, nov:10, dez:11 };
const hoje = new Date();
const dias = [...t.matchAll(/iniciada em\s+(\d{1,2})\s+de\s+([a-zç]{3})[a-zç.]*\s+de\s+(\d{4})/gi)]
  .map(m => Math.round((hoje - new Date(+m[3], MESES[m[2].toLowerCase()] ?? 0, +m[1])) / 86400000));
const variacoes = [...t.matchAll(/(\d+)\s+anúncios usam/g)].map(m => +m[1]);
const cardsLidos = (t.match(/Identificação da biblioteca/g) || []).length;
const anunciantes = [...new Set([...t.matchAll(/\n([^\n]+)\n(?:Patrocinado|Patrocinada)/g)].map(m => m[1]))];
const paginas = [...new Set([...document.querySelectorAll('a[href*="facebook.com/"]')].map(a => a.href)
  .filter(h => /facebook\.com\/(\d{6,}|[A-Za-z0-9.]+)\/?$/.test(h) && !/ads\/library|l\.php/.test(h)))].slice(0, 3);

JSON.stringify({
  busca: new URL(location.href).searchParams.get('q'),
  anunciosAtivos: resultados ? +resultados.replace(/\./g, '') : cardsLidos,
  cardsLidos,
  diasMaisAntigo: dias.length ? Math.max(...dias) : null,
  diasMaisNovo: dias.length ? Math.min(...dias) : null,
  novosUltimos7Dias: dias.filter(d => d <= 7).length,
  maiorVariacao: variacoes.length ? Math.max(...variacoes) : 1,
  anunciantes,
  paginas
});
